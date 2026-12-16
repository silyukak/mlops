"""Локальный обход ошибки libgit2 при переносе экспериментов DVC в WSL."""

import sys
from importlib.metadata import distribution
from pathlib import Path
from tempfile import NamedTemporaryFile

package = distribution("scmrepo")
path = Path(str(package.locate_file("scmrepo/git/backend/pygit2/__init__.py"))).resolve()
if sys.prefix == sys.base_prefix or not path.is_relative_to(Path(sys.prefix).resolve()):
    raise SystemExit("Запусти скрипт в виртуальном окружении проекта.")
if package.version != "3.6.2":
    raise SystemExit("Для этой версии scmrepo сначала проверь, сохраняется ли ошибка.")

# При NotImplementedError scmrepo автоматически пробует следующий бэкенд (Dulwich).
original = """            except GitError as exc:
                raise SCMError(f"Git failed to fetch ref from '{url}'") from exc"""
patched = """            except GitError as exc:
                if (
                    str(exc) == "object is not a committish"
                    and url.startswith("file://")
                    and refspecs
                    and all(ref.startswith("refs/exps/") for ref in refspecs)
                ):
                    raise NotImplementedError from exc
                raise SCMError(f"Git failed to fetch ref from '{url}'") from exc"""

source = path.read_text(encoding="utf-8")
if patched in source:
    print("Исправление уже установлено.")
elif source.count(original) != 1:
    raise SystemExit("Код scmrepo отличается от ожидаемого. Файл оставлен без изменений.")
else:
    # Заменяем файл целиком, чтобы не затронуть кеш uv через жёсткую ссылку.
    with NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf-8", delete=False) as file:
        file.write(source.replace(original, patched))
    temporary = Path(file.name)
    temporary.chmod(path.stat().st_mode)
    temporary.replace(path)
    print("Для локального переноса экспериментов DVC включён резервный бэкенд Dulwich.")
