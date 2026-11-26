"""Tiny local HTTP app for the DevSecOps foundation capstone."""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
def greet(name):
   return f"Hello, {name}! Welcome to DevSecOps Lesson 8."
def response_for(path):
   if path == "/":
      return 200, greet("learner") + "\n"
   if path == "/health":
      return 200, "OK\n"
   return 404, "Not found\n"
class Handler(BaseHTTPRequestHandler):
   def do_GET(self):
      status, message = response_for(self.path)
      payload = message.encode("utf-8")
      self.send_response(status)
      self.send_header("Content-Type", "text/plain; charset=utf-8")
      self.send_header("Content-Length", str(len(payload)))
      self.end_headers()
      self.wfile.write(payload)
if __name__ == "__main__":
   host = os.getenv("APP_HOST", "127.0.0.1")
   HTTPServer((host, 8000), Handler).serve_forever()
