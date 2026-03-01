from flask import Flask, render_template, request, redirect, url_for, session
import db


app = Flask(__name__)

app.secret_key = b'Pasecret'

@app.route("/accueil1")
def acceuil1():
	return render_template("/accueil1.html")

@app.route("/connec")
def connec():
	return render_template("/connec.html")
	
@app.route("/connexion", methods = ['POST'])
def login():
	if request.form.get("username"):
		session['username'] = request.form.get("username")
		with db.connect() as conn:
			with conn.cursor() as cur:
				cur.execute("SELECT pseudo FROM utilisateur")
				result = cur.fetchall()
				a = True
				for elem in result:
					if session['username'].lower() == elem[0].lower():
						a = False
				if a :
					cur.execute("insert into utilisateur(pseudo) values (%s)", (session['username'],))
		return redirect(url_for('accueil2'))
	return render_template('connexion.html')  
	
@app.route("/accueil2")
def accueil2():
	return render_template("/accueil2.html")
	
@app.route("/celebrites")
def celebr():
	with db.connect() as conn:
		with conn.cursor() as cur:
			cur.execute("SELECT * FROM personne WHERE pfiche is not NULL")
			result = cur.fetchall()
	return render_template("celebrites.html", clist = result)

@app.route("/celebrfiche/<int:cid>")
def celebrfiche(cid):
	with db.connect() as conn:
		with conn.cursor() as cur:
			cur.execute(" select * from personne where id_pers = %s" , (cid,))
			result = cur.fetchone()
			cur.execute(" select* from realise,personne,oeuvre_cine, s_v where personne.id_pers = %s and id_oc = oeuvre_sv and num_sv = num and realise.id_pers = personne.id_pers" , (cid,))
			acinfos = cur.fetchall()
			cur.execute(" select* from realise,personne,oeuvre_cine, s_v where personne.id_pers = %s and id_oc = oeuvre_sv and num_sv = num and realise.id_pers = personne.id_pers" , (cid,))
			reainfos = cur.fetchall()
	return render_template("fichecel.html", pinfos = result, acinfos = acinfos, reainfos = reainfos)

	
@app.route("/oeuvrescine")
def oeuvres ():
	with db.connect() as conn:
		with conn.cursor() as cur:
			cur.execute("SELECT * FROM oeuvre_cine WHERE ofiche is not NULL;")
			result = cur.fetchall()
	return render_template("oeuvrescine.html", olist = result)

@app.route("/listeoeufiche/<int:oid>")
def oeuvrefiche(oid):
	with db.connect() as conn:
		with conn.cursor() as cur:
			cur.execute("SELECT * FROM oeuvre_cine, s_v WHERE id_oc = %s AND oeuvre_sv = id_oc AND classe.id_oc = oeuvre_cine.id_oc", (oid,))
			result = cur.fetchall()
			cur.execute("SELECT * FROM oeuvre_cine, classe WHERE id_oc = %s AND AND classe.id_oc = oeuvre_cine.id_oc ", (oid,))
			gresult = cur.fetchall()
	return render_template("ficheoeu.html", oinfos = result, genres = gresult)
	

	return render_template("ficheoeuvre.html", oflist = result)
		
@app.route("/creation")
def creation():
	return render_template("creation.html")
	
@app.route("/creationceleb")
def creationcel():
	return render_template("creationceleb.html")

@app.route("/creation_celeb", methods = ['POST'])
def createurceleb ():
	celeb_nom = request.form.get("nom_cel")
	celeb_prenom = request.form.get("prenom_cel")
	if not celeb_nom or not celeb_prenom:
		return redirect(url_for("creationcel"))
	
	ac = request.form.getlist("Aoc")
	dateac = request.form.getlist("dateac")
	pers = request.form.getlist("perso")

	rea = request.form.getlist("Roc")
	daterea = request.form.getlist("daterea")

	with db.connect() as conn:
		with conn.cursor() as cur:
			cur.execute("SELECT nom, prenom, pfiche FROM personne")
			result = cur.fetchall()
			for elem in result:
				if celeb_nom.lower().replace(" ", "") == elem[0].lower().replace(" ", "") and celeb_prenom.lower().replace(" ", "") == elem[1].lower().replace(" ", "") and elem[2] != None :
					return redirect(url_for("fichexist")) 
			cur.execute("insert into personne(nom, prenom, pfiche) values (%s,%s,%s)", (celeb_nom, celeb_prenom, session['username'] , ))
			if ac[0] and ac[1] and dateac[0] :
				cur.execute("SELECT nom, type FROM oeuvre_cine")
				result = cur.fetchall()
				a = True
				for elem in result:
					if ac[0].lower().replace(" ", "") == elem[0].lower().replace(" ", "") and ac[1].lower().replace(" ", "") == elem[1].lower().replace(" ", ""):
						a = False
				if a :	
					cur.execute("insert into oeuvre_cine(nom, type) values (%s,%s)", (ac[0], ac[1],))
					cur.execute("insert into s_v(date_sv, oeuvre_sv) values (%s,(SELECT id_oc FROM oeuvre_cine WHERE nom = %s ORDER BY id_oc LIMIT 1))", (dateac[0], ac[0],))
				cur.execute("SELECT id_pers, num FROM personne, s_v, oeuvre_cine WHERE personne.nom = %s AND personne.prenom = %s AND oeuvre_cine.nom = %s AND id_oc = oeuvre_sv" ,(celeb_nom, celeb_prenom, ac[0],))
				result = cur.fetchone()
				cur.execute("insert into acteur(id_pers, num_sv, personnage) values (%s,%s,%s)", (result.id_pers, result.num, pers,)) 
			if rea[0] and rea[1] and dateac[0] :
				cur.execute("SELECT nom, type FROM oeuvre_cine")
				result = cur.fetchall()
				a = True
				for elem in result:
					if rea[0].lower().replace(" ", "") == elem[0].lower().replace(" ", "") and rea[1].lower().replace(" ", "") == elem[1].lower().replace(" ", ""):
						a = False
				if a :	
					cur.execute("insert into oeuvre_cine(nom, type) values (%s,%s)", (rea[0], rea[1],))
					cur.execute("insert into s_v(date_sv, oeuvre_sv) values (%s,(SELECT id_oc FROM oeuvre_cine WHERE nom = %s ORDER BY id_oc LIMIT 1))", (daterea[0], rea[0],))
				cur.execute("SELECT id_pers, num FROM personne, s_v, oeuvre_cine WHERE personne.nom = %s AND personne.prenom = %s AND oeuvre_cine.nom = %s AND id_oc = oeuvre_sv" ,(celeb_nom, celeb_prenom, rea[0],))
				result = cur.fetchone()
				cur.execute("insert into realise(id_pers, num_sv) values (%s,%s)", (result.id_pers, result.num,))
	return render_template("bravo.html")

@app.route("/creationoeuvre")
def creationoeuv():
	return render_template("creationoeuvre.html")
	
@app.route("/creation_oeuvre", methods = ['POST'])
def createuroeuv():	
	oeuvre_nom = request.form.get("nom_oeu")
	oeuvre_type = request.form.get("type_oeu")
	if not oeuvre_nom or not oeuvre_type:
		return redirect(url_for("creationoeuv"))
		
	if request.form.get("estrans") == 'oui':
		trans = request.form.get("trans_oeu")
	
		
	if not request.form.getlist("date_sv")[0] and not request.form.getlist("date")[0]:
		return redirect(url_for("creationoeuv"))
	if not request.form.getlist("date")[0]:
		date = request.form.getlist("date_sv")
	else:  
		date = request.form.getlist("date")
	
	genre = request.form.get("genre").split()
	print(genre)	
	with db.connect() as conn:
		with conn.cursor() as cur:
			cur.execute("SELECT nom, type, ofiche FROM oeuvre_cine")
			result = cur.fetchall()
			for elem in result:
				if oeuvre_nom.lower().replace(" ", "") == elem[0].lower().replace(" ", "") and oeuvre_type.lower().replace(" ", "") == elem[1].lower().replace(" ", "") and elem[2] != None :
					return redirect(url_for("fichexist")) 
			cur.execute("insert into oeuvre_cine(nom, type, ofiche) values (%s,%s,%s)", (oeuvre_nom, oeuvre_type, session['username'] , ))
			for elem in date:
				cur.execute("insert into s_v(date_sv, oeuvre_sv) values (%s, (SELECT id_oc FROM oeuvre_cine WHERE nom = %s ORDER BY id_oc LIMIT 1))", (elem, oeuvre_nom,))
			if request.form.get("estrans") == 'oui':
				("insert into transforme(id_oeuvre_base, id_oeuvre_transf) values (%s, %s)", (oeuvre_nom, trans,))
			for ge in genre:
				cur.execute("SELECT nom FROM genre")
				result = cur.fetchall()
				a = True
				for elem in result:
					if ge.lower().replace(" ", "") == elem[0].lower().replace(" ", ""):
						a = False
				if a :
					cur.execute("insert into genre(nom) values (%s)", (ge, ))
				cur.execute("insert into classe(nom, id_oc) values (%s,(SELECT id_oc FROM oeuvre_cine WHERE nom = %s ORDER BY id_oc LIMIT 1))", (ge, oeuvre_nom,))
	return render_template("bravo.html")
	
if __name__ == '__main__':
    app.run(debug=False)
