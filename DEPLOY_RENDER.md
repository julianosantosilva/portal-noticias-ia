# 🚀 Como Colocar o Portal de Notícias IA Online

## Passo 1: Criar Repositório no GitHub

1. Acesse: https://github.com/new
2. Nome do repositório: `portal-noticias-ia`
3. Deixe como **Público**
4. **NÃO** marque "Add a README file"
5. Clique em **Create repository**

## Passo 2: Conectar seu Código ao GitHub

Abra o terminal na pasta `Noticias_IA` e execute:

```bash
git remote add origin https://github.com/julianosantosilva/portal-noticias-ia.git
git branch -M main
git push -u origin main
```

Se pedir usuário e senha:
- Usuário: `julianosantosilva`
- Senha: Use um **Personal Access Token** (não a senha do GitHub)

### Como criar Personal Access Token:
1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token → Marque `repo` → Generate token
3. Copie o token e use como senha

## Passo 3: Deploy no Render

1. Acesse: https://render.com
2. Faça login com GitHub
3. Clique em **New +** → **Web Service**
4. Conecte o repositório `portal-noticias-ia`
5. Configure:
   - **Name**: `portal-noticias-ia` (ou outro nome)
   - **Region**: Oregon (US West)
   - **Branch**: main
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: Free
6. Clique em **Create Web Service**

## Passo 4: Aguardar Deploy

- O Render vai instalar as dependências e iniciar o app
- Aguarde 2-5 minutos
- Quando aparecer "Live", seu site está no ar! 🎉

## 🌐 Seu Site Estará Online

URL será algo como: `https://portal-noticias-ia.onrender.com`

## ⚠️ Importante

- Apps gratuitos no Render "dormem" após 15 minutos sem uso
- Primeira visita após "dormir" pode demorar 30-60 segundos
- Para manter sempre ativo, considere upgrade para plano pago

## 🆘 Problemas?

Se der erro no deploy:
1. Verifique os logs no Render
2. Confirme que todos os arquivos foram enviados ao GitHub
3. Verifique se `Procfile` e `requirements.txt` estão corretos
