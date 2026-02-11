"""
Portal de Notícias sobre Inteligência Artificial
"""
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-noticias-ia-2026')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///noticias_ia.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Flag para inicialização
_db_initialized = False

def init_db_once():
    global _db_initialized
    if not _db_initialized:
        with app.app_context():
            db.create_all()
            _db_initialized = True
            print('✅ Banco de dados criado!')

# Modelos
class Categoria(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False, unique=True)
    slug = db.Column(db.String(50), nullable=False, unique=True)
    descricao = db.Column(db.String(200))
    noticias = db.relationship('Noticia', backref='categoria', lazy=True)

class Noticia(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), nullable=False, unique=True)
    resumo = db.Column(db.Text)
    conteudo = db.Column(db.Text, nullable=False)
    imagem_url = db.Column(db.String(500))
    autor = db.Column(db.String(100), default='Redação IA News')
    categoria_id = db.Column(db.Integer, db.ForeignKey('categoria.id'))
    visualizacoes = db.Column(db.Integer, default=0)
    likes = db.Column(db.Integer, default=0)
    data_publicacao = db.Column(db.DateTime, default=datetime.utcnow)
    destaque = db.Column(db.Boolean, default=False)
    tags = db.Column(db.String(200))  # Separadas por vírgula
    
    def get_tags_list(self):
        if self.tags:
            return [t.strip() for t in self.tags.split(',')]
        return []

# Rotas
@app.route('/')
def index():
    try:
        init_db_once()
        
        # Criar dados exemplo se não existirem
        if Categoria.query.count() == 0:
            criar_dados_exemplo()
        
        noticias_destaque = Noticia.query.filter_by(destaque=True).order_by(Noticia.data_publicacao.desc()).limit(3).all()
        noticias_recentes = Noticia.query.order_by(Noticia.data_publicacao.desc()).limit(6).all()
        categorias = Categoria.query.all()
        
        return render_template('index.html', 
                             noticias_destaque=noticias_destaque,
                             noticias_recentes=noticias_recentes,
                             categorias=categorias)
    except Exception as e:
        import traceback
        return f"<h1>Erro</h1><pre>{traceback.format_exc()}</pre>", 500

@app.route('/noticia/<slug>')
def noticia_detalhes(slug):
    init_db_once()
    noticia = Noticia.query.filter_by(slug=slug).first_or_404()
    noticia.visualizacoes += 1
    db.session.commit()
    
    # Notícias relacionadas
    relacionadas = Noticia.query.filter(
        Noticia.categoria_id == noticia.categoria_id,
        Noticia.id != noticia.id
    ).limit(3).all()
    
    return render_template('noticia.html', noticia=noticia, relacionadas=relacionadas)

@app.route('/categoria/<slug>')
def categoria(slug):
    init_db_once()
    cat = Categoria.query.filter_by(slug=slug).first_or_404()
    noticias = Noticia.query.filter_by(categoria_id=cat.id).order_by(Noticia.data_publicacao.desc()).all()
    return render_template('categoria.html', categoria=cat, noticias=noticias)

@app.route('/buscar')
def buscar():
    init_db_once()
    termo = request.args.get('q', '')
    
    if termo:
        noticias = Noticia.query.filter(
            (Noticia.titulo.contains(termo)) | 
            (Noticia.resumo.contains(termo)) |
            (Noticia.conteudo.contains(termo))
        ).order_by(Noticia.data_publicacao.desc()).all()
    else:
        noticias = Noticia.query.order_by(Noticia.data_publicacao.desc()).all()
    
    return render_template('buscar.html', noticias=noticias, termo=termo)

@app.route('/like/<int:noticia_id>')
def like_noticia(noticia_id):
    init_db_once()
    noticia = Noticia.query.get_or_404(noticia_id)
    noticia.likes += 1
    db.session.commit()
    return redirect(url_for('noticia_detalhes', slug=noticia.slug))

def criar_dados_exemplo():
    # Categorias
    categorias = [
        Categoria(nome='ChatGPT & LLMs', slug='chatgpt-llms', descricao='Modelos de linguagem e chatbots'),
        Categoria(nome='Machine Learning', slug='machine-learning', descricao='Aprendizado de máquina'),
        Categoria(nome='Robótica', slug='robotica', descricao='Robôs e automação'),
        Categoria(nome='Ética em IA', slug='etica-ia', descricao='Questões éticas e sociais'),
        Categoria(nome='IA Generativa', slug='ia-generativa', descricao='Geração de imagens, vídeos e áudio')
    ]
    
    for cat in categorias:
        db.session.add(cat)
    db.session.commit()
    
    # Notícias exemplo
    noticias = [
        Noticia(
            titulo='OpenAI lança GPT-5 com capacidades revolucionárias',
            slug='openai-lanca-gpt5-revolucionario',
            resumo='Novo modelo promete entender contextos complexos e raciocinar como humanos.',
            conteudo='A OpenAI anunciou hoje o lançamento do GPT-5, seu modelo de linguagem mais avançado até o momento. Com 10 trilhões de parâmetros, o GPT-5 demonstra capacidades impressionantes de raciocínio lógico, compreensão de contexto e geração de código. Em testes preliminares, o modelo superou humanos em diversas tarefas cognitivas complexas.',
            imagem_url='https://images.unsplash.com/photo-1677442136019-21780ecad995?w=1920&q=80',
            categoria_id=1,
            destaque=True,
            tags='OpenAI, GPT-5, LLM, Inovação'
        ),
        Noticia(
            titulo='Robô humanoide da Tesla começa a trabalhar em fábricas',
            slug='robo-tesla-fabricas',
            resumo='Optimus Gen 2 já está operando em linhas de produção da Tesla.',
            conteudo='O robô humanoide Optimus Gen 2 da Tesla começou oficialmente a trabalhar nas fábricas da empresa. Com 1,73m de altura e capacidade de carregar até 20kg, o robô executa tarefas repetitivas com precisão. Elon Musk afirma que até 2027, os robôs estarão disponíveis para venda ao público.',
            imagem_url='https://images.unsplash.com/photo-1485827404703-89b55fcc595e?w=1920&q=80',
            categoria_id=3,
            destaque=True,
            tags='Tesla, Robótica, Optimus, Automação'
        ),
        Noticia(
            titulo='IA detecta câncer com 99% de precisão em novo estudo',
            slug='ia-detecta-cancer-precisao',
            resumo='Algoritmo de deep learning supera médicos em diagnóstico precoce.',
            conteudo='Pesquisadores da Universidade de Stanford desenvolveram um algoritmo de inteligência artificial capaz de detectar câncer de pulmão com 99% de precisão. O sistema analisa imagens de tomografia e identifica tumores em estágios iniciais, quando o tratamento é mais eficaz. A tecnologia pode salvar milhares de vidas.',
            imagem_url='https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?w=1920&q=80',
            categoria_id=2,
            destaque=True,
            tags='Saúde, Deep Learning, Diagnóstico, Medicina'
        ),
        Noticia(
            titulo='União Europeia aprova lei regulamentando IA',
            slug='ue-aprova-lei-ia',
            resumo='Nova legislação estabelece regras para uso ético de inteligência artificial.',
            conteudo='A União Europeia aprovou a primeira lei abrangente sobre inteligência artificial do mundo. A legislação classifica sistemas de IA por nível de risco e estabelece requisitos de transparência, segurança e responsabilidade. Empresas que violarem as regras podem ser multadas em até 7% do faturamento global.',
            imagem_url='https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1920&q=80',
            categoria_id=4,
            tags='Regulação, Europa, Ética, Legislação'
        ),
        Noticia(
            titulo='DALL-E 4 gera vídeos realistas a partir de texto',
            slug='dalle4-gera-videos',
            resumo='Nova versão do modelo da OpenAI cria vídeos de até 2 minutos.',
            conteudo='A OpenAI revelou o DALL-E 4, capaz de gerar vídeos realistas a partir de descrições textuais. O modelo pode criar cenas complexas com múltiplos personagens, movimentos fluidos e iluminação cinematográfica. A tecnologia promete revolucionar a indústria de entretenimento e publicidade.',
            imagem_url='https://images.unsplash.com/photo-1620712943543-bcc4688e7485?w=1920&q=80',
            categoria_id=5,
            tags='DALL-E, Vídeo, IA Generativa, OpenAI'
        ),
        Noticia(
            titulo='Google DeepMind resolve problema matemático de 50 anos',
            slug='deepmind-resolve-problema-matematico',
            resumo='IA encontra solução para conjectura não resolvida desde 1970.',
            conteudo='O Google DeepMind anunciou que sua IA AlphaProof resolveu uma conjectura matemática que desafiava pesquisadores há mais de 50 anos. O sistema combina aprendizado por reforço com raciocínio simbólico para explorar milhões de possibilidades. A descoberta abre caminho para avanços em criptografia e computação quântica.',
            imagem_url='https://images.unsplash.com/photo-1635070041078-e363dbe005cb?w=1920&q=80',
            categoria_id=2,
            tags='DeepMind, Matemática, Pesquisa, Google'
        )
    ]
    
    for noticia in noticias:
        db.session.add(noticia)
    db.session.commit()
    print('✅ Dados exemplo criados!')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
