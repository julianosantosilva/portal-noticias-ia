# 📋 PASSOS PARA COLOCAR NO AR

## 1️⃣ CRIAR REPOSITÓRIO NO GITHUB

Acesse este link e siga:
👉 https://github.com/new

- Nome: `portal-noticias-ia`
- Público
- NÃO marque nada
- Clique "Create repository"

## 2️⃣ CONECTAR AO GITHUB

Copie e cole estes comandos no terminal (um de cada vez):

```bash
cd Noticias_IA
git remote add origin https://github.com/julianosantosilva/portal-noticias-ia.git
git branch -M main
git push -u origin main
```

**Vai pedir senha:** Use um Personal Access Token
- Crie aqui: https://github.com/settings/tokens
- Clique "Generate new token (classic)"
- Marque "repo"
- Copie o token e use como senha

## 3️⃣ DEPLOY NO RENDER

Acesse: 👉 https://render.com

1. Login com GitHub
2. Clique "New +" → "Web Service"
3. Procure `portal-noticias-ia` e clique "Connect"
4. Preencha:
   - Name: `portal-noticias-ia`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. Clique "Create Web Service"

## 4️⃣ PRONTO! 🎉

Aguarde 3-5 minutos e seu site estará no ar!

URL: `https://portal-noticias-ia.onrender.com`
