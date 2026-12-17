import csv

communes_2021=[]
with open('donnees_2021.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        communes_2021.append(row)
print(communes_2021)
print(communes_2021[0])
print(communes_2021[52])

"""

communes_2021=[[communes_2021[i+1][2],int(communes_2021[i+1][5])] for i in range(len(communes_2021)-1)]
print(communes_2021)



communes=[]
with open('metadonnees_communes.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        communes.append(row)
#print(communes)



communes=[[communes[i+118][2],communes[i+118][3]] for i in range(len(communes)-121)]
#print(communes)



communes_2008=[]
with open('donnees_2008.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        communes_2008.append(row)
communes_2008=[[communes_2008[i+1][2]+communes_2008[i+1][5],int(communes_2008[i+1][9])] for i in range(len(communes_2008)-1)]
#print(communes_2008)



communes_2016=[]
with open('donnees_2016.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        communes_2016.append(row)
communes_2016=[[communes_2016[i+1][2]+communes_2016[i+1][5],int(communes_2016[i+1][9])] for i in range(len(communes_2016)-1)]

communes_2023=[]
with open('donnees_2023.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        communes_2023.append(row)
communes_2023=[[communes_2023[i+1][2]+communes_2023[i+1][5],int(communes_2023[i+1][10])] for i in range(len(communes_2023)-1)]


#print(len(communes))
#print(len(communes_2008))
#print(len(communes_2016))
#print(len(communes_2021))
#print(len(communes_2023))



A=0
S=0
for i in range(len(communes)):
    if communes[i][1]=='Auxerre':
  #      print(communes[i][0],'Auxerre',i)
        A=communes[i][0]
    if communes[i][1]=='Sens':
 #       print(communes[i][0],'Sens',i)
        S=communes[i][0]

#print(A)
#print(S)



C=[[] for i in range(400)]
for i in range(33800,34200):
    C[i-33800]=communes[i]
    c=C[i-33800][0]
    for j in range(len(communes_2008)):
        if communes_2008[j][0]==c:
            C[i-33800]=C[i-33800]+[communes_2008[j][1]]
    for j in range(len(communes_2016)):
        if communes_2016[j][0]==c:
            C[i-33800]=C[i-33800]+[communes_2016[j][1]]
    for j in range(len(communes_2021)):
        if communes_2021[j][0]==c:
            C[i-33800]=C[i-33800]+[communes_2021[j][1]]
    for j in range(len(communes_2023)):
        if communes_2023[j][0]==c:
            C[i-33800]=C[i-33800]+[communes_2023[j][1]]

#print(C)



dates=[2008,2016,2021,2023]
A_pop=[]
S_pop=[]

for i in range(len(C)):
    if C[i][0]==A:
        A_pop=[C[i][2],C[i][3],C[i][4],C[i][5]]
    if C[i][0]==S:
        S_pop=[C[i][2],C[i][3],C[i][4],C[i][5]]

#print(dates)
#print(A_pop)
#print(S_pop)



from matplotlib import pyplot as plt

plt.plot(dates,A_pop,color='b')
plt.plot(dates,S_pop,color='r')
plt.scatter(dates,A_pop,color='b')
plt.scatter(dates,S_pop,color='r')
plt.title("Population à Auxerre et Sens")
plt.ylabel('Population')
plt.xlabel('Années')

#plt.show()



import numpy as np

dates_new=[2008,2060]

plt.scatter(dates,A_pop,color='b')
plt.scatter(dates,S_pop,color='r')
plt.title("Population à Auxerre et Sens")
plt.ylabel('Population')
plt.xlabel('Années')
coefA=np.polyfit(dates,A_pop,1)
poly1d_fnA=np.poly1d(coefA)
plt.plot(dates_new, poly1d_fnA(dates_new),color='b',linestyle='dashed')
coefS=np.polyfit(dates,S_pop,1)
poly1d_fnS=np.poly1d(coefS)
plt.plot(dates_new, poly1d_fnS(dates_new),color='r',linestyle='dashed')
plt.show()

"""
