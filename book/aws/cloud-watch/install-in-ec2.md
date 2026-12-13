## Install Cloud Watch in EC2 Instance
- Create EC2CloudWatch role before performing below steps
- Select `CloudWatchAgentAdminPolicy` to above rols. This will have ssm (system manager) read and write access. Our cloud watch configurations can be stored in ssm to reuse
- Install collectd if you want `collectd` logs to be collected to cloudwatch
```
sudo yum install -y collectd
```
- Install amazon cloud agent
```
sudo yum install -y amazon-cloudwatch-agent
```
- Run the wizard
```
sudo /opt/aws/amazon-cloudwatch-agent/bin/amazon-cloudwatch-agent-config-wizard
```
- After running above wizard, all config goes to ssm (AWS Systems Manager/Parameter Store) and also to local file `/opt/aws/amazon-cloudwatch-agent/bin/config.json`
- check file if it exists
```
ls /opt/aws/amazon-cloudwatch-agent/bin/config.json
```
- see file content
```
cat /opt/aws/amazon-cloudwatch-agent/bin/config.json
```
- Use below command to refer ssm file
```
sudo /opt/aws/amazon-cloudwatch-agent/bin/amazon-cloudwatch-agent-ctl -a fetch-config -m ec2 -c ssm:AmazonCloudWatch-linux -s
```
- Use below command to refer file in local
```
sudo /opt/aws/amazon-cloudwatch-agent/bin/amazon-cloudwatch-agent-ctl -a fetch-config -m ec2 -c file:/opt/aws/amazon-cloudwatch-agent/etc/amazon-cloudwatch-agent.json -s
```
- check status
```
sudo systemctl status amazon-cloudwatch-agent
```
```
sudo /opt/aws/amazon-cloudwatch-agent/bin/amazon-cloudwatch-agent-ctl -a status
```
- restart
```
sudo systemctl restart amazon-cloudwatch-agent
```
- stop
```
sudo /opt/aws/amazon-cloudwatch-agent/bin/amazon-cloudwatch-agent-ctl -a stop
```
- start
```
sudo /opt/aws/amazon-cloudwatch-agent/bin/amazon-cloudwatch-agent-ctl -a start
```
- Enable on boot
```
sudo systemctl enable amazon-cloudwatch-agent
```
- If logs still dont appear after restart. Check the agent's own log for errors (permissions, config syntax, missing IAM policy)
```
sudo tail -f /opt/aws/amazon-cloudwatch-agent/logs/amazon-cloudwatch-agent.log
```