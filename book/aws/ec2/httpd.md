- install httpd server
```
sudo yum install httpd
```
- give admin previleges
```
sudo su
```
- add content to index html
```
echo "<html><body><h1>Welcome to EC2 Instance</h1></body></html>" > /var/www/html/index.html

or

echo "Hello world" > /var/www/html/index.html
```
- start server
```
sudo service httpd start
```
- open public ip in browser. shoud see html content from above httpd server
- give admin previleges
```
sudo su
```
- Check logs
```
cd /var/log/httpd
```
- ls. We will see 2 logs access_log, error_log
- check any file
```
cat access_log
```