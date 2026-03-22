skaitli = [4, 20, 21, 17, 36, 39]
skaitli.append(48)
skaitlis_divdesmit = skaitli.pop(1)
print(f"Skaitļi: {skaitli}")
kopsumma = 0
skaits = 0
for s in skaitli:
    kopsumma += s
    skaits += 1
videjais = kopsumma / skaits 
print(f"Summa: {kopsumma}")
print(f"Vidējā vērtība: {videjais}")
para_skaitli = []
for s in skaitli:
    if s % 2 == 0:
        para_skaitli.append(s)
print(f"Pāra skaitļi: {para_skaitli}")
pirmie_tris = skaitli[:3]
pedejie_divi = skaitli[-2:]
katrs_otrais = skaitli[::2]
print(f"Pirmie 3 skaitļi: {pirmie_tris}")
print(f"Pedējie 2 skaitļi: {pedejie_divi}")
print(f"Katrs otrais skaitlis: {katrs_otrais}")

studenti = {"Anna": 85, "Jānis": 72, "Līga": 95}
print(f"Vecais saraksts: {studenti}")
studenti["Oskars"] = 92
studenti["Jānis"] = 85
print(f"Jaunais saraksts: {studenti}")
print("\nStudentu saraksts:")
for vards, atzime in studenti.items():
    print(f"Students: {vards}, Atzīme: {atzime}")
labakais_students = ""
augstaka_atzime = 0
for vards, atzime in studenti.items():
    if atzime > augstaka_atzime:
        augstaka_atzime = atzime
        labakais_students = vards
print(f"\n Students ar augstāko atzīmi ir {labakais_students} {augstaka_atzime}")