import onnx

for path in ["models/mobilenet_pt.onnx", "models/mobilenet_tf.onnx"]:
    model = onnx.load(path)
    onnx.checker.check_model(model)

    print(f"\nModel: {path}")
    print("Validation: OK")
    print("Producer:", model.producer_name)
    print("IR version:", model.ir_version)

    for opset in model.opset_import:
        print("Opset:", opset.domain or "ai.onnx", opset.version)

    print("Nodes:", len(model.graph.node))
    print("Initializers:", len(model.graph.initializer))

    for item in model.graph.input:
        print("Input:", item.name, onnx.helper.printable_type(item.type))

    for item in model.graph.output:
        print("Output:", item.name, onnx.helper.printable_type(item.type))

    print("First operation:", model.graph.node[0].op_type)
    print("Last operation:", model.graph.node[-1].op_type)
