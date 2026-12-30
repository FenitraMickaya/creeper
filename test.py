import socketserver
import threading

class PopUpServer(socketserver.BaseRequestHandler):
    def handle(self):
        # Get the data sent by the client
        data = self.request.recv(1024)
        
        if data == b'catch me if you can':
            # Display the popup on the server's screen
            display_popup("Catch Me If You Can", "Your notification is here!")
        
        else:
            # Forward the message to other clients
            self.server.sendall(data)

def display_popup(title, message):
    # Create a new window with no title bar or border
    hwnd = win32gui.CreateWindowEx(
        0, "PopUp", None,
        win32con.WS_OVERLAPPEDWINDOW | win32con.WS_VISIBLE,
        win32api.GetSystemMetrics(win32con.SM_CXSCREEN) - 200,
        win32api.GetSystemMetrics(win32con.SM_CYSCREEN) - 100,
        400, 200, None, None
    )
    
    # Set the window text
    win32gui.SetWindowText(hwnd, f"{title}\n\n{message}")

if __name__ == "__main__":
    PORT = 9999
    
    with socketserver.TCPServer(("", PORT), PopUpServer) as httpd:
        print(f"Serving on port {PORT}...")
        
        # Start a separate thread to receive messages from clients
        threading.Thread(target=httpd.serve_forever).start()