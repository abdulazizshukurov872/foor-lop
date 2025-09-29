for son in range(1,21,1):
    if son % 2  == 0:
        print(son)


yigindi = 0
for i in range(5):
    son = int(input(f"{i+1}-sonni kiriting: "))
    yigindi=yigindi+son
print(yigindi)


matn="Abdulaziz yaxshi bola"
unli="u,a,i,o"
for harf in matn:
    if harf in unli:
        print(harf,end="")


royxat=[12,34,5,6,-3,-0,2,4,6,-5,-9]
musbatsonlar=[-3,-0,-5,-9]
for sonlar in royxat:
    if sonlar in musbatsonlar:
        print(f'Musbat sonlar:{musbatsonlar}')