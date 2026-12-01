# Bénin Tech Labs — site vitrine

> **Projet fictif.** Bénin Tech Labs n'existe pas : le nom de l'entreprise, ses
> contenus et ses coordonnées ont été créés pour ce projet de démonstration.

Site vitrine de sept pages pour une entreprise de conseil IT et de
développement logiciel.

**Démo en ligne :** https://dev-chris06.github.io/site-entreprise/
**Fiche du projet :** https://dev-chris06.github.io/projets/site-vitrine.html

## Pages

Accueil, À propos, Services, Projets, Carrières, Blog et Contact.

## Fonctionnalités

- Navigation adaptée au mobile et lien d'accès direct au contenu.
- Thème clair ou sombre, mémorisé dans le navigateur.
- Sections de services et de projets avec appels à l'action.
- Métadonnées Open Graph, `sitemap.xml` et `robots.txt`.

## Technologies

HTML, CSS et JavaScript, sans framework ni étape de build. Le site fonctionne
en ouvrant `index.html` directement.

- `styles.css` : styles globaux, composants et thèmes.
- `main.js` : menu mobile, bascule de thème, animations et formulaire de contact.
- `assets/` : images, polices et icônes.

## Lancer le site en local

Ouvrir `index.html` dans un navigateur, ou servir le dossier :

```bash
npx serve .
# ou
python3 -m http.server 8000
```

## Déploiement

Site statique publié via GitHub Pages depuis la branche `main`. Compatible
Netlify, Vercel ou Cloudflare Pages sans configuration supplémentaire.

## Licence

Le code est publié sous licence MIT (voir [LICENSE](LICENSE)).

Les images du dossier `assets/images/` ne sont pas couvertes par cette licence
et restent la propriété de leurs auteurs.
