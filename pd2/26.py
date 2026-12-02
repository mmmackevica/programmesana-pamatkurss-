'''
autors : marta marija mackevica
datums: 02.12.2026
programma aprēķina varoņa dueļa punktus.
'''
vards = input("Ievadi varoņa vārdu: ")
hp_punkti = int(input("hp punkti: "))
uzbrukuma_jauda = float(input("uzbrukuma spēks: "))

# speletajs sanem papildus hp punktus, lai kompensetu zaudetos punktus 

atlikusie_hp_punkti = hp_punkti - uzbrukuma_jauda + hp_punkti // 10
print(f"{vards} duelī iegūst {atlikusie_hp_punkti:.1f} punktus!")
