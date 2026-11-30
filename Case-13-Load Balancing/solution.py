class LoadBalancer:
    def __init__(self,servers):
        self.servers=servers
        self.current_server=0
    def get_server(self):
        server=self.servers[self.current_server]
        self.current_server=(self.current_server+1)%len(self.servers)
        return server
servers=["Server 1", "Server 2", "Server 3"]
load_balancer=LoadBalancer(servers)
for i in range(10):
    server=load_balancer.get_server()
    print(f"Request {i+1}->{server}")
