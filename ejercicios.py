
# ejercicios 1
edad=19;
semestre= '3°';
carrera= 'Ingeniería en Biotecnología';

print(edad, semestre, carrera)

a=10;
b= 80;

suma= a+b;

print(suma)

# ejercicios 2
materias= ['física','cálculo','biología','química'];
print(materias[2]);
print(materias[:2]);
print(materias[2:]);

# ejercicios 3

calificación= int(input("Escribe tu calificación: "));
if calificación >= int(70):
    print("A huevo pasaste!")
else:
    print("Ya chingaste...")


# ejercicio 4
calificacionBM= int(input("Calificación de balance de materia: "));
calificacionBE= int(input("Calificación de Balance de energía: "));
calificaciónQM= int(input("Calificación Química: "))
calificaciónPo= int(input("Calificación Política Mexicana: "))

suma= calificacionBE+calificacionBM+calificaciónQM+calificaciónPo;
promedio=int(suma/4);

if promedio >= int(70):
    print(promedio)
    print("A huevo pasaste!")
else:
    print(promedio)
    print("Ya chingaste...")

# ejercicio 5
n= int(input("Cuántas materias vas a meter? "))
materiasnumero= []
for i in range(n):
    materiametida= input("Nombre de la materia: ")
    materiasnumero.append(materiametida)
print (materiasnumero)

# ejercicio 6
número= int(input("Cuántos números vas a meter? "));
lista=[];

for i in range(número):
    metida= int(input("Mete un número: "));
    lista.append(metida)
print(lista)

for i in lista:
    if i >= 10:
        print(i)


