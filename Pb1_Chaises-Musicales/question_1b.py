# Programme permettant de connaitre le nombre de rotations nécessaire pour 
# que le repas soit convivial en fonction d'une consigne de rotation donnée



def rotation(convives, consigne_rotation): # concrètement, la fonction effectue les changements de place selon la consigne de rotation
	convives_prochain = {}
	for convive, chaise in convives.items():
		convives_prochain[convive] = consigne_rotation[chaise]
	return convives_prochain

def check_voisins(convives, est_voisin): # concrètement la fonction vérifie si les convives sont voisins ou non
	est_voisin_2 = {}
	for duo in est_voisin.keys():
			voisin1, voisin2 = duo.split("/")
			test = convives[voisin1] - convives[voisin2]
			if test in [-1, 1, len(convives)-1]:
				est_voisin_2[voisin1+"/"+voisin2] = True
			else:
				est_voisin_2[voisin1+"/"+voisin2] = est_voisin[voisin1+"/"+voisin2]
	return est_voisin_2




def main(consigne_rotation):
# La fonction que l'on lance pour connaitre le nombre de rotations minimum pour telle consigne

	convives = {
		"Jacques": 1,
		"Hubert": 2,
		"Ombelline": 3,
		"Georges": 4,
		"Alexa": 5,
		"Léa": 6
	} # ça veut dire que Jacques est sur la chaise 1, Hubert sur la chaise 2 etc...

	est_voisin = {
		"Jacques/Hubert": False,
		"Jacques/Ombelline": False,
		"Jacques/Georges": False,
		"Jacques/Alexa": False,
		"Jacques/Léa": False,

		"Hubert/Ombelline": False,
		"Hubert/Georges": False,
		"Hubert/Alexa": False,
		"Hubert/Léa": False,

		"Ombelline/Georges": False,
		"Ombelline/Alexa": False,
		"Ombelline/Léa": False,

		"Georges/Alexa": False,
		"Georges/Léa": False,

		"Alexa/Léa": False
	}
	  # False signifie qu'ils ne se sont jamais parlé, True, qu'ils se sont déjà parlé


	nb_rotations = 0 # On initialise le compteur de rotations 

	est_voisin = check_voisins(convives, est_voisin) # On vérifie les voisins pour le placement de départ

	print(convives) # Debug/visualisation moche
	while False in est_voisin.values(): # On va recommencer ce qu'il y a en dessous autant de fois qu'il leé faut pour que tout le monde ait discuté avec tout le monde
		convives = rotation(convives, consigne_rotation) # On rotatione les convives
		est_voisin = check_voisins(convives, est_voisin) # On vérifie les voisins pour le nouveau placement
		nb_rotations += 1 # Une rotation de plus

		#print(convives) # debug/visualisation
		#print(est_voisin) # debug/visualisation
		#print("\n") # pour faciliter la lecture du debug/visualisation (saut de ligne)

	print("Nombre de rotations:", nb_rotations) # On affiche le résultat (= le nombre de rotations)




consigne_rotation = {
	1: 2, # ici on peut changer le 2 si on veut
	2: 5, # ici on peut changer le 5 si on veut
	3: 1, # etc...
	4: 4, # Mais il faut quand même que ce soit logique sinon ça va boucler (ne pas envoyer deux personnes sur la même chaise par exemple)
	5: 6,
	6: 3
}
# La consigne de rotation
# '1: 2' signifie que celui qui est sur la chaise 1 ira sur la chaise 2 à la prochaine rotation,
# '2: 5' que celui qui est sur la chaise 2 ira sur la chaise 5 et ainsi de suite
# Pour changer la consigne modifiez juste les valeurs après les ':'


_consigne_rotation_sans_solution = {
	1: 2,
	2: 3,
	3: 1,
	4: 4,
	5: 6,
	6: 5
} # Exemple d'une consigne de rotation sans solution (fais une boucle infinie)


main(consigne_rotation) # Ne pas enlever la ligne
