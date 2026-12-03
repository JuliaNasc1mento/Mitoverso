from app import db
from app.models.personagem import Personagem


def cadastrar_personagens():
    personagens = [
       { 
            'nome': 'Caos',
            'categoria': 'Primordiais',
            'descricao': 'Ser primordial que existia antes da criação do universo. De sua essência surgiram as primeiras divindades e os elementos da existência.',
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