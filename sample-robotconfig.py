imap_host = 'your-imap-host'
imap_user = 'yourid@email.com'
imap_pass = 'password'
dbusername = 'dbusername'
dbpassword = 'dbuserpassword'
dbhostname = 'localhost'
dbname = "my_w0ma_moqp"
"""
Added for V3.1.o for ssh tunneling to a remote server database
"""
TUNNEL_HOST_PORT=('your.server.ip.address', 22) # Server IP and SSH port
TUNNEL_USER='your_remote_ssh_user'              # Virtualmin admin or root user
TUNNEL_PASS='your_remote_server_password'       # Use password or kay, comment out the unused
TUNNEL_KEY='/path/to/your/id_rsa'               # Use key or password, comment out the unused
TUNNEL_BIND_ADDR=('127.0.0.1', 3306)            # MySQL location inside the server
logroot = './testfiles/logs/'
logpath = logroot + 'submitted/'
logwait = logroot + 'waiting/'
logready = logroot + 'ready/'
logfurther = logroot + 'humanreview/'
LOGPROCESSORS = 'user1@yourhost.org'
ROBOTSENDER = 'robotid@yourhost.org'
