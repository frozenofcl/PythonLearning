const http = require("http");
 
const server = http.createServer((req, res) => {
  res.end("Hello from a server");
}); 
 
server.listen(1);