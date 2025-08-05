class BaseClass:
         # Class Constructor
         def __init__(self, name="BaseClass"):
             self.name=name
             self.connected=False
         # Connect Method
         def connect(self):
             if not self.connected:
                 self.connected=True
                 return f"[{self.name}] Connected."
             else:
                 return f"[{self.name}] Already connected."
         # Disconnect Method
         def disconnect(self):
             if self.connected:
                 self.connected=False
                 return f"[{self.name}] Disconnected."
             else:
                 return f"[{self.name}] Already disconnected."
         # Send Method
         def send(self, data):
             if self.connected:
                 return f"[{self.name}] Sending: {data}"
             else:
                 return f"[{self.name}] Not connected, cannot send."
         # Get Method
         def get(self):
             if self.connected:
                data = "10" # Simulated received data
                return f"[{self.name}] Retrieving data: {data}"
             else: 
                return None
         # Ping Method
         def ping(self):
             if self.connected:
                 return f"[{self.name}] Ping: Pong"
             else:
                 return f"[{self.name}] Ping failed, not connected."
                 
         # Command Loop Method
         def commandloop(self):
             while self.connected:
                 commmand=input(">> ")
                 
                 if command=="disconnect":
                    self.disconnect()
                    break # Assuming break after disconnecting
                 elif command=="connect":
                    self.connect()
                 elif command=="ping":
                    print(self.ping())
                 elif command=="get":
                    print(self.get))
                 elif command.startswith("send "):
                    self.send(command[5:])
                 else:
                    print("Unknown Command!")
                 