CREATE TABLE oeuvre_cine (
	 id_oc SERIAL PRIMARY KEY,
    nom TEXT NOT NULL,
    type TEXT NOT NULL,
    ofiche TEXT REFERENCES utilisateur(pseudo)  
);

CREATE TABLE s_v (
    num SERIAL PRIMARY KEY,
    date_sv DATE NOT NULL,
    oeuvre_sv INTEGER REFERENCES oeuvre_cine(id_oc) 
);

CREATE TABLE personne (
    id_pers SERIAL PRIMARY KEY,
    nom TEXT NOT NULL,
    prenom TEXT NOT NULL,
    pfiche TEXT REFERENCES utilisateur(pseudo)
);

CREATE TABLE utilisateur (
    pseudo TEXT PRIMARY KEY
);

CREATE TABLE moderateur (
    id_mod SERIAL PRIMARY KEY,
    pseudo TEXT 
);

CREATE TABLE genre (
    nom TEXT PRIMARY KEY
);

CREATE TABLE avis (
    id_oc INTEGER REFERENCES oeuvre_cine(id_oc),
    pseudo TEXT REFERENCES utilisateur(pseudo),
    PRIMARY KEY (id_oc, pseudo)
);

CREATE TABLE favoris (
    id_oc INTEGER REFERENCES oeuvre_cine(id_oc),
    pseudo TEXT REFERENCES utilisateur(pseudo),
    PRIMARY KEY (id_oc, pseudo)
);

CREATE TABLE a_commente (
    pseudo TEXT REFERENCES utilisateur(pseudo),
    num INTEGER REFERENCES s_v(num),
    id_mod INTEGER REFERENCES moderateur(id_mod),
    date DATE NOT NULL,
    PRIMARY KEY (pseudo, num, id_mod)
);

CREATE TABLE suspend (
    pseudo TEXT REFERENCES utilisateur(pseudo),
    id_mod INTEGER REFERENCES moderateur(id_mod),
    PRIMARY KEY (pseudo, id_mod)
);

CREATE TABLE modifie (
    id_mod INTEGER REFERENCES moderateur(id_mod),
    id_oc INTEGER REFERENCES oeuvre_cine(id_oc),
    description TEXT,
    PRIMARY KEY (id_mod, id_oc)
);

CREATE TABLE realise (
    id_pers INTEGER REFERENCES personne(id_pers),
    num_sv INTEGER REFERENCES s_v(num),
    PRIMARY KEY (id_pers, num_sv)
);

CREATE TABLE acteur (
    id_pers INTEGER REFERENCES personne(id_pers),
    personnage TEXT,
    num_sv INTEGER REFERENCES s_v(num),
    PRIMARY KEY (id_pers, num_sv)
);

CREATE TABLE classe (
    nom TEXT REFERENCES genre(nom),
    id_oc INTEGER REFERENCES oeuvre_cine(id_oc),
    PRIMARY KEY (nom, id_oc)
);

CREATE TABLE transforme (
    id_oeuvre_base INTEGER REFERENCES oeuvre_cine(id_oc),
    id_oeuvre_transf INTEGER REFERENCES oeuvre_cine(id_oc),
    PRIMARY KEY (id_oeuvre_base, id_oeuvre_transf)
);



-- Si vous voulez supprimer : 

DROP TABLE oeuvre_cine, s_v, personne,utilisateur, moderateur,genre ,avis,favoris,a_commente,suspend,modifie , realise, acteur, classe, transforme CASCADE;



