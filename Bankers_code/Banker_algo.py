from operator import add,sub
import time
import os

''''''
#global initialisation
allocated=[]
total_allocated=[]
available=[[]]
max=[]
need = []
resource=[]
finish=[]
safe_squence=[]
req = []
''''''


def myInput():
    global n,m,resource
    n = int(input("Enter the number of processes: "))
    m = int(input("Enter the number of resources: "))
    resource= list(map(int,input("Enter the total instances of resource: ").split()))
    print("Enter the allocated matrix: ")
    for i in range(n):
        allocated.append(list(map(int,input().split())))
    print("Enter the maximum resource matrix: ")
    for i in range(n):
        max.append(list(map(int,input().split())))
    
def bankers_algo():
    global need,safe_squence,finish
    finish = [False]*n
    safe_squence=[]
    total_allocated=[]
    need=[]

    for i in range(m):
       total_allocated.append(0)

    for i in range(n):
        need.append([])
        for j in range(m):
          need[i].append(max[i][j] - allocated[i][j])
          total_allocated[j]+=allocated[i][j]

    available[0]=list(map(sub,resource,total_allocated))

    completed_process=0
    i=j=0
    deadFlag=0

    while completed_process<n:
        if finish[i]==False and check(need[i],available[j]):
          available.append(release_resource(available[j],allocated[i]))
          
          finish[i]=True
          safe_squence.append(i)
          completed_process+=1
          
          Myprint(j)
          
          if i==n-1:
               i=0
          else:
               i+=1 
          j+=1
          time.sleep(3)

        else:
            if i==n-1:
               i=0
            else:
               i+=1

            deadFlag+=1
            if deadFlag==n:
               print('DEADLOCK!!')
               exit(0)
    
    print('\n\n\n SAFE SEQUENCE: <',end='')
    for p in safe_squence:
       print('P'+str(p),', ',end='')
    print('\b\b>\n\n')
                   
def check(List1, List2):
    #to check List1 < List2
    for inst in range(m):
      if not List1[inst]<=List2[inst]:
         return False
    return True

def release_resource(availableList, allocatedList):
   return list(map(add,availableList,allocatedList))

def Myprint(j):
    os.system('cls')

    print(' {0:7}    {1:{5}}  {2:{5}}  {3:{5}}  {4:{5}}'.format('Process','Allocated','Max','Available','Need',m*3))

    print('{0:7}  '.format(' '),end='')
    for i in range(4):
       print('  ',end='')
       for k in range(65,65+m):
          print('{0:3}'.format(chr(k)),end='')

    for i in range(n):
       print('\n {0:7} '.format('P'+str(i)),end='')
       for col in (allocated,max,available,need):
          if j<i and col==available:
            for each in range(m):
                print('{0:3}'.format(' '),end='')
          else:
            for each in col[i]:
                print('{0:3}'.format(each),end='')
          print(end='  ')

    print('\n\nFinish Status ')
    for i in range(n):
       print('{0:5}'.format('P'+str(i)),end=' ')
    print()
    for state in finish:
       print('{0:5s}'.format(str(state)),end=' ')
       
def request():
    global need
    choice = input("Does any of the processes request additional resource? (Y/n?) ")
    if choice=='Y':
        i = int(input("Enter the process number/ID which requires resource: "))
        print("Enter the requested resource instances: ",)
        req=list(map(int,input().split()))
        if check(req,need[i]) and check(req,available[i]):
            allocated[i]=list(map(add,allocated[i],req))
            bankers_algo()
        else:
            print("It is unsafe. Hence not granted")
        
''''''
# main code

myInput()
bankers_algo()
request()
''''''