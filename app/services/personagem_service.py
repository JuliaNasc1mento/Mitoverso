from app import db
from app.models.personagem import Personagem


def cadastrar_personagens():
    personagens = [
        {
            'nome': 'Caos',
            'categoria': 'Primordiais',
            'descricao': 'Ser primordial que existia antes da criação do universo. De sua essência surgiram as primeiras divindades e os elementos da existência.',
            'imagem': 'img/personagens/caos.jpeg'
        },

        {
            'nome': 'Érebo',
            'categoria': 'Primordiais',
            'descricao': 'Divindade primordial que personificava as trevas profundas e a escuridão que existia nas regiões subterrâneas do universo.',
            'imagem': 'img/personagens/erebo.jpeg'
        },

        {
            'nome': 'Eros',
            'categoria': 'Primordiais',
            'descricao': 'Divindade primordial que representava a força do amor, do desejo e da atração. Sua presença era fundamental para a união e a geração de novas formas de vida.',
            'imagem': 'img/personagens/eros.jpeg'
        },
        
        {
            'nome': 'Éter',
            'categoria': 'Primordiais',
            'descricao': 'Divindade primordial que personificava o ar puro e luminoso das regiões superiores do céu, onde habitavam os deuses.',
            'imagem': 'img/personagens/eter.jpeg'
        },

        {
            'nome': 'Gaia',
            'categoria': 'Primordiais',
            'descricao': 'Deusa primordial que personificava a Terra. Foi uma das primeiras entidades a surgir do Caos e deu origem a diversas divindades, titãs e criaturas.',
            'imagem': 'img/personagens/gaia.jpeg'
        },

        {
            'nome': 'Hémera',
            'categoria': 'Primordiais',
            'descricao': 'Deusa primordial que personificava o dia e a luz que iluminava a Terra, sucedendo a escuridão da noite.',
            'imagem': 'img/personagens/hemera.jpeg'
        },

        {
            'nome': 'Nix',
            'categoria': 'Primordiais',
            'descricao': 'Deusa primordial que personificava a noite. Uma das entidades mais antigas e poderosas, era mãe de diversas divindades relacionadas à escuridão e ao destino.',
            'imagem': 'img/personagens/nix.jpeg'
        },

        {
            'nome': 'Tártaro',
            'categoria': 'Primordiais',
            'descricao': 'Divindade primordial que personificava o abismo mais profundo do mundo inferior. Também representava o lugar sombrio onde eram aprisionados os seres considerados perigosos pelos deuses.',
            'imagem': 'img/personagens/tartaro.jpeg'
        },

        {
            'nome': 'Urano',
            'categoria': 'Primordiais',
            'descricao': 'Deus primordial que personificava o céu. Filho e consorte de Gaia, foi pai dos Titãs, dos Ciclopes e dos Hecatônquiros.',
            'imagem': 'img/personagens/urano.jpeg'
        },

        {
            "nome": "Atlas",
            "categoria": "Titãs",
            "descricao": "Titã condenado por Zeus a sustentar os céus sobre os ombros após a derrota dos Titãs na Titanomaquia.",
            "imagem": "img/personagens/titãs/atlas.jpeg"
        },

        {
            "nome": "Céos",
            "categoria": "Titãs",
            "descricao": "Titã associado à inteligência, ao conhecimento e ao eixo celestial. Filho de Urano e Gaia.",
            "imagem": "img/personagens/titãs/ceos.jpeg"
        },

        {
            "nome": "Crio",
            "categoria": "Titãs",
            "descricao": "Titã ligado às constelações e às forças celestes. Filho de Urano e Gaia.",
            "imagem": "img/personagens/titãs/crio.jpeg"
        },

        {
            "nome": "Cronos",
            "categoria": "Titãs",
            "descricao": "Titã que governou o universo após destronar seu pai, Urano. Foi posteriormente derrotado por Zeus.",
            "imagem": "img/personagens/titãs/cronos.jpeg"
        },

        {
            "nome": "Febe",
            "categoria": "Titãs",
            "descricao": "Titânide associada à luz profética e à sabedoria. Avó de Apolo e Ártemis.",
            "imagem": "img/personagens/titãs/febe.jpeg"
        },

        {
            "nome": "Hipérion",
            "categoria": "Titãs",
            "descricao": "Titã associado à luz celestial e à observação. Pai de Hélio, Selene e Eos.",
            "imagem": "img/personagens/titãs/hiperion.jpeg"
        },

        {
            "nome": "Iápeto",
            "categoria": "Titãs",
            "descricao": "Titã considerado ancestral de importantes figuras da humanidade, como Prometeu, Epimeteu e Atlas.",
            "imagem": "img/personagens/titãs/iapeto.jpeg"
        },

        {
            "nome": "Mnemósine",
            "categoria": "Titãs",
            "descricao": "Titânide personificação da memória e mãe das nove Musas, fruto de sua união com Zeus.",
            "imagem": "img/personagens/titãs/mnemosine.jpeg"
        },

        {
            "nome": "Oceano",
            "categoria": "Titãs",
            "descricao": "Titã que personificava o grande rio que circundava o mundo e era considerado pai dos rios e das oceânides.",
            "imagem": "img/personagens/titãs/oceano.jpeg"
        },

        {
            "nome": "Prometeu",
            "categoria": "Titãs",
            "descricao": "Titã conhecido por roubar o fogo dos deuses e entregá-lo à humanidade, sendo punido por Zeus.",
            "imagem": "img/personagens/titãs/prometeu.jpeg"
        },

        {
            "nome": "Reia",
            "categoria": "Titãs",
            "descricao": "Titânide, esposa de Cronos e mãe de importantes deuses olímpicos, incluindo Zeus, Hera, Poseidon, Hades, Deméter e Héstia.",
            "imagem": "img/personagens/titãs/reia.jpeg"
        },

        {
            "nome": "Têmis",
            "categoria": "Titãs",
            "descricao": "Titânide associada à justiça divina, à ordem, às leis e aos costumes.",
            "imagem": "img/personagens/titãs/temis.jpeg"
        },

        {
            "nome": "Teia",
            "categoria": "Titãs",
            "descricao": "Titânide associada à visão, ao brilho e à luz celestial. Mãe de Hélio, Selene e Eos.",
            "imagem": "img/personagens/titãs/teia.jpeg"
        },

        {
            "nome": "Tétis",
            "categoria": "Titãs",
            "descricao": "Titânide das águas e esposa de Oceano, considerada mãe dos rios e das oceânides.",
            "imagem": "img/personagens/titãs/tetis.jpeg"
        },

        {
            'nome': 'Amaltéia',
            'categoria': 'Espíritos',
            'descricao': 'Cabra divina que, em uma das versões do mito, amamentou e protegeu Zeus durante sua infância em Creta.',
            'imagem': 'img/personagens/espiritos/amalteia.jpg'
        },

        {
            'nome': 'Anfitrite',
            'categoria': 'Espíritos',
            'descricao': 'Divindade marinha, filha de Nereu e esposa de Poseidon, considerada rainha dos mares.',
            'imagem': 'img/personagens/espiritos/anfitrite.jpg'
        },

        {
            'nome': 'Calipso',
            'categoria': 'Espíritos',
            'descricao': 'Ninfa que vivia na ilha de Ogígia e manteve Odisseu ao seu lado durante anos, oferecendo-lhe a imortalidade.',
            'imagem': 'img/personagens/espiritos/calipso.jpg'
        },

        {
            'nome': 'Circe',
            'categoria': 'Espíritos',
            'descricao': 'Feiticeira que vivia na ilha de Eéia e transformou os companheiros de Odisseu em animais por meio de sua magia.',
            'imagem': 'img/personagens/espiritos/circe.jpg'
        },

        {
            'nome': 'Erínias',
            'categoria': 'Espíritos',
            'descricao': 'Divindades vingadoras que perseguiam aqueles que cometiam crimes graves, especialmente contra a própria família.',
            'imagem': 'img/personagens/espiritos/erinias.jpg'
        },

        {
            'nome': 'Eurínome',
            'categoria': 'Espíritos',
            'descricao': 'Oceânide, filha de Oceano e Tétis, associada às águas primordiais e às antigas divindades do Olimpo.',
            'imagem': 'img/personagens/espiritos/euriome.jpg'
        },

        {
            'nome': 'Melíades',
            'categoria': 'Espíritos',
            'descricao': 'Ninfas associadas aos freixos, árvores que, segundo a tradição, nasceram do sangue de Urano.',
            'imagem': 'img/personagens/espiritos/meliades.jpg'
        },

        {
            'nome': 'Métis',
            'categoria': 'Espíritos',
            'descricao': 'Titânide associada à sabedoria, à prudência e à astúcia. Foi a primeira esposa de Zeus e mãe de Atena.',
            'imagem': 'img/personagens/espiritos/metis.jpg'
        },

        {
            'nome': 'Psique',
            'categoria': 'Espíritos',
            'descricao': 'Jovem mortal de extraordinária beleza que, após superar diversas provações, tornou-se imortal e esposa de Eros.',
            'imagem': 'img/personagens/espiritos/psique.jpg'
        },

        {
            'nome': 'Afrodite',
            'categoria': 'Deuses',
            'descricao': 'Deusa do amor, da beleza, do desejo e da fertilidade.',
            'imagem': 'img/personagens/deuses/afrodite.jpg'
        },

        {
            'nome': 'Anfitrite',
            'categoria': 'Deuses',
            'descricao': 'Deusa marinha, esposa de Poseidon e rainha dos mares.',
            'imagem': 'img/personagens/deuses/anfitrite.jpg'
        },

        {
            'nome': 'Apolo',
            'categoria': 'Deuses',
            'descricao': 'Deus da música, da profecia, da cura, da luz e das artes.',
            'imagem': 'img/personagens/deuses/apolo.jpg'
        },

        {
            'nome': 'Ares',
            'categoria': 'Deuses',
            'descricao': 'Deus da guerra, da violência e dos conflitos.',
            'imagem': 'img/personagens/deuses/ares.jpg'
        },

        {
            'nome': 'Ártemis',
            'categoria': 'Deuses',
            'descricao': 'Deusa da caça, da natureza selvagem e da proteção dos animais. Também associada à Lua.',
            'imagem': 'img/personagens/deuses/artemis.jpg'
        },

        {
            'nome': 'Atena',
            'categoria': 'Deuses',
            'descricao': 'Deusa da sabedoria, da estratégia militar, das artes e do conhecimento.',
            'imagem': 'img/personagens/deuses/atena.jpg'
        },

        {
            'nome': 'Deméter',
            'categoria': 'Deuses',
            'descricao': 'Deusa da agricultura, das colheitas e da fertilidade da terra.',
            'imagem': 'img/personagens/deuses/demeter.jpg'
        },

        {
            'nome': 'Dionísio',
            'categoria': 'Deuses',
            'descricao': 'Deus do vinho, das festas, do teatro e do êxtase.',
            'imagem': 'img/personagens/deuses/dionisio.jpg'
        },

        {
            'nome': 'Hades',
            'categoria': 'Deuses',
            'descricao': 'Deus do mundo dos mortos e governante do submundo.',
            'imagem': 'img/personagens/deuses/hades.jpg'
        },

        {
            'nome': 'Hefesto',
            'categoria': 'Deuses',
            'descricao': 'Deus do fogo, da metalurgia, da forja e dos trabalhos artesanais.',
            'imagem': 'img/personagens/deuses/hefesto.jpg'
        },

        {
            'nome': 'Hélio',
            'categoria': 'Deuses',
            'descricao': 'Deus solar que atravessava o céu diariamente conduzindo sua carruagem.',
            'imagem': 'img/personagens/deuses/helio.jpg'
        },

        {
            'nome': 'Hera',
            'categoria': 'Deuses',
            'descricao': 'Deusa do casamento, da família e da maternidade, esposa de Zeus e rainha dos deuses.',
            'imagem': 'img/personagens/deuses/hera.jpg'
        }

        {
            'nome': 'Hécate',
            'categoria': 'Deuses',
            'descricao': 'Deusa da magia, da bruxaria, dos caminhos e das encruzilhadas.',
            'imagem': 'static/img/personagens/deuses/hecate.jpg'
        }

        {
            'nome': 'Hermes',
            'categoria': 'Deuses',
            'descricao': 'Deus dos mensageiros, dos viajantes, do comércio e dos ladrões. Também conduzia as almas ao mundo dos mortos.',
            'imagem': 'static/img/personagens/deuses/hermes.jpg'
        },

        {
            'nome': 'Héstia',
            'categoria': 'Deuses',
            'descricao': 'Deusa do lar, da família e do fogo sagrado.',
            'imagem': 'static/img/personagens/deuses/hestia.jpg'
        },

        {
            'nome': 'Ilítia',
            'categoria': 'Deuses',
            'descricao': 'Deusa dos partos e protetora das mulheres durante o nascimento.',
            'imagem': 'static/img/personagens/deuses/ilitia.jpg'
        },

        {
            'nome': 'Poseidon',
            'categoria': 'Deuses',
            'descricao': 'Deus dos mares, dos terremotos e dos cavalos, irmão de Zeus e Hades.',
            'imagem': 'static/img/personagens/deuses/poseidon.jpg'
        },
        
        {
            'nome': 'Zeus',
            'categoria': 'Deuses',
            'descricao': 'Deus dos céus, dos raios e dos trovões, considerado o rei dos deuses do Olimpo.',
            'imagem': 'static/img/personagens/deuses/zeus.jpg'
        }

    ]

    try:
        cadastrados = 0

        for dados in personagens:
            existe = Personagem.query.filter_by(
                nome=dados['nome']
            ).first()

            if existe is None:
                personagem = Personagem(**dados)
                db.session.add(personagem)
                cadastrados += 1

        db.session.commit()

        print(f'{cadastrados} personagens cadastrados com sucesso!')

    except Exception as erro:
        db.session.rollback()
        print(f'Erro ao cadastrar personagens: {erro}')


def buscar_por_categoria(categoria):
    return Personagem.query.filter_by(categoria=categoria).order_by(Personagem.nome.asc()).all()

def atualizar_personagem(nome, novos_dados):
    personagem = Personagem.query.filter_by(nome=nome).first()

    if not personagem:
        return False

    campos_permitidos = ["nome", "categoria", "descricao", "imagem"]

    for campo, valor in novos_dados.items():
        if campo in campos_permitidos:
            setattr(personagem, campo, valor)

    db.session.commit()

    return True

def excluir_personagem(nome):
    personagem = Personagem.query.filter_by(nome=nome).first()

    if personagem:
        db.session.delete(personagem)
        db.session.commit()
        return True

    return False