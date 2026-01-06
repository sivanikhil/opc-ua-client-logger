from opcua import Server
import time
import random

server = Server()
server.set_endpoint("opc.tcp://localhost:4840")
server.set_server_name("Python OPC UA Simulation Server")

uri = "http://example.com/opcua"
idx = server.register_namespace(uri)

objects = server.get_objects_node()
myobj = objects.add_object(idx, "MySimulation")

tags = {}
for i in range(1, 11):
    tag = myobj.add_variable(idx, f"Tag{i}", 0)
    tag.set_writable()
    tags[f"Tag{i}"] = tag

server.start()
print("OPC UA Server started at opc.tcp://localhost:4840")

try:
    while True:
        for tag in tags.values():
            tag.set_value(random.randint(1, 100))
        time.sleep(1)

except KeyboardInterrupt:
    print("Stopping OPC UA Server")

finally:
    server.stop()
