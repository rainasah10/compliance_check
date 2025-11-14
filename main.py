import csv
import paramiko

ssh_client=paramiko.SSHClient()

f=open("C:\\Users\\DELL\\Desktop\\abc.csv","r")
re=csv.reader(f)
header=next(re)
router=dict()
for row in re:
    router[row[0]]={"Switch IP":row[1],"Login ID":row[2]," Encrypted Password":row[3],"Ecrypted Enable Password":row[4],"Port":row[5]}
    #row=[i.replace("","")for i in row]
    print(router)
print("Connecting to {router["Switch IP"]}")
try:
    ssh_client.coneect(**router,look_for_keys=False,allow_agent=False)
    if ssh_client.get_transport().is_active==True:
        print("We are connected to the switch IP {router["Switch IP"]}")

except Exception as e:
    with open(filename,"_log.txt",a) as f:
        print("IP Address is not connected",e,file=f)

#Checking port status in python
shell=ssh_client.invoke_shell()
shell.send("Show interfaces stata \n")
output=shell.recv(10000)
output=output.decode('utf-8')#converting from binary to str
second_lines=output.splitlines()[1]
#print(second_lines)
if not "connected" in second_lines:
    try:
        shell.send("no shut\n")
        output1=shell.recv(10000)
        output1=output1.decode#this output should be in log file
    except Exceptio as e:
        with open(filename, "_log.txt", a) as f:
            print("A Exception occured", e, file=f)
else:
    print(output)
