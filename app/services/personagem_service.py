from app import db
from app.models.personagem import Personagem


def cadastrar_personagens():
    personagens = [
       { 
            'nome': 'Caos',
            'categoria': 'Primordiais',
            'descricao': 'Ser primordial que existia antes da criação do universo. De sua essência surgiram as primeiras divindades e os elementos da existência.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        { 
            'nome': 'Gaia',
            'categoria': 'Primordiais',
            'descricao': 'Deusa primordial da Terra e mãe de diversas gerações de seres divinos. Representa a natureza, a fertilidade e a origem da vida.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        { 
            'nome': 'Tártaro',
            'categoria': 'Primordiais',
            'descricao': 'Divindade primordial que representa o abismo profundo do universo. Também é o lugar onde são aprisionados seres divinos derrotados.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        { 
            'nome': 'Eros',
            'categoria': 'Primordiais',
            'descricao': 'Força primordial do desejo e da união. Representa o impulso que permite a aproximação entre os seres e o desenvolvimento da criação.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        }, 

        { 
            'nome': 'Nix',
            'categoria': 'Primordiais',
            'descricao': 'Deusa primordial da noite, responsável por representar a escuridão e o período de repouso.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        { 
            'nome': 'Érebo',
            'categoria': 'Primordiais',
            'descricao': 'Divindade primordial que representa as trevas profundas e a escuridão do mundo.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        { 
            'nome': 'Éter',
            'categoria': 'Primordiais',
            'descricao': 'Divindade que representa a luz pura e brilhante das regiões superiores do céu.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        { 
            'nome': 'Hémera',
            'categoria': 'Primordiais',
            'descricao': 'Deusa primordial que representa o dia e a chegada da claridade ao mundo.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        }
    ]

    for dados in personagens:
        existe = Personagem.query.filter_by(
            nome=dados["nome"]
        ).first()

        if existe is None:
            personagem = Personagem(**dados)
            db.session.add(personagem)

    db.session.commit()

def buscar_por_categoria(categoria):
    return Personagem.query.filter_by(
        categoria=categoria
    ).order_by(Personagem.nome.asc()).all()