# Run Java jar
- Using nohub
```
nohup java -jar ~/opt/java-services/my-app.jar &
```
- Remove jar
```
sudo rm ~/opt/java-services/my-app.jar
```
- Useful commands
```
ps xw
sudo rm nohup.out
sudo rm -rf logs/

ls -alh
ls -ltr
sudo ls -alh /opt/java-services/
ls -alh /opt/java-services/
ls -ltr /opt/java-services/
ls -alh /opt/java-services/my-app.jar

tail -n 100 app.log
tail -f app.log
tail -f nohup.out
```
- Disk usage
```
df -h
```
- force kill
```
sudo kill -9 id
```