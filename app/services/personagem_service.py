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
        },

        {
            'nome': 'Urano',
            'categoria': 'Titãs',
            'descricao': 'Titã primordial associado ao Céu. Companheiro de Gaia e pai dos Titãs, Ciclopes e Hecatônquiros.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Cronos',
            'categoria': 'Titãs',
            'descricao': 'Titã associado ao tempo e antigo soberano dos deuses. Derrubou Urano, mas posteriormente foi derrotado por Zeus.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Reia',
            'categoria': 'Titãs',
            'descricao': 'Titânide, esposa de Cronos e mãe dos principais deuses olímpicos. Ajudou Zeus a escapar de ser devorado pelo pai.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Oceano',
            'categoria': 'Titãs',
            'descricao': 'Titã que representa o grande rio que circunda o mundo. É associado à origem das águas.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Tétis',
            'categoria': 'Titãs',
            'descricao': 'Titânide ligada às águas e à maternidade. Também aparece como mãe de diversas divindades aquáticas.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Céos',
            'categoria': 'Titãs',
            'descricao': 'Titã associado ao conhecimento celeste e aos mistérios dos astros.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Crio',
            'categoria': 'Titãs',
            'descricao': 'Titã relacionado às constelações e aos movimentos celestes.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Hipérion',
            'categoria': 'Titãs',
            'descricao': 'Titã associado à luz celestial e à origem dos astros luminosos.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Iápeto',
            'categoria': 'Titãs',
            'descricao': 'Titã ancestral de importantes personagens ligados à humanidade, incluindo Prometeu e Atlas.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Febe',
            'categoria': 'Titãs',
            'descricao': 'Titânide associada à luz profética e à sabedoria.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Têmis',
            'categoria': 'Titãs',
            'descricao': 'Titânide que representa a justiça, a ordem divina e as leis naturais.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Mnemósine',
            'categoria': 'Titãs',
            'descricao': 'Titânide que representa a memória e é mãe das nove Musas.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Teia',
            'categoria': 'Titãs',
            'descricao': 'Titânide associada ao brilho e à luminosidade dos astros.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Atlas',
            'categoria': 'Titãs',
            'descricao': 'Titã condenado a sustentar o céu sobre os ombros após a derrota dos Titãs.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Prometeu',
            'categoria': 'Titãs',
            'descricao': 'Titã conhecido por proteger a humanidade e entregar o fogo aos mortais, desafiando Zeus.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Epimeteu',
            'categoria': 'Titãs',
            'descricao': 'Titã irmão de Prometeu que recebeu Pandora como esposa, apesar das advertências do irmão.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Métis',
            'categoria': 'Titãs',
            'descricao': 'Oceânide associada à prudência e à inteligência. Mãe de Atena, foi engolida por Zeus devido a uma profecia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Hélio',
            'categoria': 'Titãs',
            'descricao': 'Titã associado ao Sol, responsável por conduzir sua carruagem luminosa pelo céu.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Zeus',
            'categoria': 'Deuses',
            'descricao': 'Rei dos deuses e senhor dos céus, dos trovões e dos relâmpagos. Liderou os Olímpicos na guerra contra os Titãs.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Hera',
            'categoria': 'Deuses',
            'descricao': 'Rainha dos deuses e deusa do casamento e da família. Esposa de Zeus, é conhecida por seu orgulho e ciúme.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Poseidon',
            'categoria': 'Deuses',
            'descricao': 'Deus dos mares, oceanos, terremotos e cavalos. Seu tridente representa seu poder sobre as águas.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Hades',
            'categoria': 'Deuses',
            'descricao': 'Deus do Submundo e governante do reino dos mortos. É irmão de Zeus e Poseidon.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Deméter',
            'categoria': 'Deuses',
            'descricao': 'Deusa da agricultura, das colheitas e da fertilidade da Terra. Mãe de Perséfone.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Héstia',
            'categoria': 'Deuses',
            'descricao': 'Deusa do fogo sagrado, do lar e da harmonia familiar.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Atena',
            'categoria': 'Deuses',
            'descricao': 'Deusa da sabedoria, da estratégia militar e das artes. Nasceu da cabeça de Zeus.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Ares',
            'categoria': 'Deuses',
            'descricao': 'Deus da guerra e dos conflitos violentos. Representa a força e a brutalidade dos combates.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Afrodite',
            'categoria': 'Deuses',
            'descricao': 'Deusa do amor, da beleza e do desejo. Segundo o mito apresentado, nasceu da espuma do mar após a queda de Urano.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Apolo',
            'categoria': 'Deuses',
            'descricao': 'Deus da música, da luz, da profecia, da cura e das artes. Irmão gêmeo de Ártemis.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Ártemis',
            'categoria': 'Deuses',
            'descricao': 'Deusa da caça, da natureza selvagem e da proteção das mulheres e dos animais.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },
        
        {
            'nome': 'Hermes',
            'categoria': 'Deuses',
            'descricao': 'Mensageiro dos deuses, associado à comunicação, às viagens, à velocidade e à astúcia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Hefesto',
            'categoria': 'Deuses',
            'descricao': 'Deus da forja, do fogo e da metalurgia. É responsável pela fabricação de armas e objetos divinos.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Dionísio',
            'categoria': 'Deuses',
            'descricao': 'Deus do vinho, das celebrações, do teatro e do êxtase. É conhecido como o deus duas vezes nascido.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Ilítia',
            'categoria': 'Deuses',
            'descricao': 'Deusa responsável pelos partos e pelo nascimento das crianças.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Hécate',
            'categoria': 'Deuses',
            'descricao': 'Deusa associada à magia, aos encantamentos, às encruzilhadas e aos mistérios.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },
        
        {
            'nome': 'Tânato',
            'categoria': 'Deuses',
            'descricao': 'Personificação divina da morte. Foi enviado para conduzir Sísifo ao Submundo.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Éris',
            'categoria': 'Deuses',
            'descricao': 'Deusa da discórdia. Sua maçã dourada provocou a disputa entre Hera, Atena e Afrodite.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Perséfone',
            'categoria': 'Deuses',
            'descricao': 'Deusa da primavera e rainha do Submundo. Filha de Deméter e esposa de Hades.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Glauco',
            'categoria': 'Deuses',
            'descricao': 'Divindade marinha que, originalmente mortal, foi transformada em deus após consumir uma erva mágica.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Perseu',
            'categoria': 'Heróis',
            'descricao': 'Herói filho de Zeus e Dânae. Ficou conhecido por derrotar Medusa e salvar Andrômeda.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Héracles (Hércules)',
            'categoria': 'Heróis',
            'descricao': 'Filho de Zeus e Alcmena, famoso por sua força extraordinária e pelos doze trabalhos que precisou realizar.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Jasão',
            'categoria': 'Heróis',
            'descricao': 'Herói que liderou os Argonautas em busca do Velocino de Ouro para recuperar seu direito ao trono.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Teseu',
            'categoria': 'Heróis',
            'descricao': 'Herói ateniense que derrotou o Minotauro e libertou os jovens enviados ao Labirinto de Creta.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Belerofonte',
            'categoria': 'Heróis',
            'descricao': 'Herói que domou Pégaso e derrotou a Quimera, uma criatura que aterrorizava a região da Lícia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Dédalo',
            'categoria': 'Heróis',
            'descricao': 'Inventor e arquiteto responsável pela construção do Labirinto de Creta e pela criação das asas usadas em sua fuga.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Ícaro',
            'categoria': 'Heróis',
            'descricao': 'Filho de Dédalo que tentou voar até o Sol utilizando asas de cera e penas, mas acabou caindo no mar.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Odisseu',
            'categoria': 'Heróis',
            'descricao': 'Rei de Ítaca conhecido por sua inteligência e astúcia. Sua viagem de retorno após a Guerra de Troia ficou conhecida como Odisseia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Aquiles',
            'categoria': 'Heróis',
            'descricao': 'Grande guerreiro grego, filho de Peleu e Tétis. Participou da Guerra de Troia e ficou conhecido por sua quase invulnerabilidade.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Pátroclo',
            'categoria': 'Heróis',
            'descricao': 'Companheiro próximo de Aquiles. Sua morte despertou a fúria do guerreiro e influenciou os rumos da Guerra de Troia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Heitor',
            'categoria': 'Heróis',
            'descricao': 'Príncipe de Troia e um dos maiores guerreiros troianos. Defendeu sua cidade durante a guerra contra os gregos.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Páris',
            'categoria': 'Heróis',
            'descricao': 'Príncipe troiano responsável por escolher Afrodite como a mais bela das deusas, decisão que contribuiu para o início da Guerra de Troia. Também conhecido como Alexandros.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Agamêmnon',
            'categoria': 'Heróis',
            'descricao': 'Rei de Micenas e comandante das forças gregas durante a Guerra de Troia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Menelau',
            'categoria': 'Heróis',
            'descricao': 'Rei de Esparta e marido de Helena. Liderou os gregos na expedição contra Troia para recuperá-la.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },
        
        {
            'nome': 'Peleu',
            'categoria': 'Heróis',
            'descricao': 'Rei mortal e pai de Aquiles. Casou-se com a ninfa Tétis.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Orestes',
            'categoria': 'Heróis',
            'descricao': 'Filho de Agamêmnon e Clitemnestra, conhecido por vingar a morte do pai.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Diomedes',
            'categoria': 'Heróis',
            'descricao': 'Guerreiro grego que participou da Guerra de Troia e ajudou na estratégia do Cavalo de Troia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Ájax, o Menor',
            'categoria': 'Heróis',
            'descricao': 'Guerreiro grego que participou da Guerra de Troia e ficou conhecido por desrespeitar o templo de Atena durante a queda da cidade.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Neoptólemo',
            'categoria': 'Heróis',
            'descricao': 'Filho de Aquiles que participou da conquista de Troia e matou o rei Príamo.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Epeu',
            'categoria': 'Heróis',
            'descricao': 'Guerreiro e construtor responsável pela fabricação do Cavalo de Troia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Palamedes',
            'categoria': 'Heróis',
            'descricao': 'Herói grego que descobriu a tentativa de Odisseu de evitar sua participação na Guerra de Troia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Orfeu',
            'categoria': 'Heróis',
            'descricao': 'Herói e músico lendário cujo canto possuía o poder de encantar seres vivos e elementos da natureza.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Castor',
            'categoria': 'Heróis',
            'descricao': 'Um dos irmãos conhecidos como Dióscuros, participante da expedição dos Argonautas.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Pólux',
            'categoria': 'Heróis',
            'descricao': 'Irmão de Castor e filho de Zeus, conhecido por suas habilidades de combate.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Fineu',
            'categoria': 'Heróis',
            'descricao': 'Rei e adivinho que recebeu ajuda dos Argonautas após ser atormentado pelas Harpias.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Egeu',
            'categoria': 'Heróis',
            'descricao': 'Rei de Atenas e pai de Teseu. Acreditando que o filho havia morrido, lançou-se ao mar.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Cécrope',
            'categoria': 'Heróis',
            'descricao': 'Primeiro rei da Ática, associado à fundação de Atenas e à disputa entre Atena e Poseidon.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Sísifo',
            'categoria': 'Heróis',
            'descricao': 'Rei de Éfira conhecido por sua inteligência e por enganar os deuses e a própria morte.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Príamo',
            'categoria': 'Heróis',
            'descricao': 'Rei de Troia e pai de Heitor, Páris e Cassandra. Presenciou a destruição de sua cidade.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Agelaus',
            'categoria': 'Heróis',
            'descricao': 'Servo que encontrou Páris quando bebê e o criou como pastor.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Eetes',
            'categoria': 'Heróis',
            'descricao': 'Rei da Cólquida e pai de Medeia. Era o guardião do Velocino de Ouro.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Pélias',
            'categoria': 'Heróis',
            'descricao': 'Rei de Iolco que tomou o trono de Jasão e o enviou em busca do Velocino de Ouro.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Preto',
            'categoria': 'Heróis',
            'descricao': 'Rei de Tirinto que enviou Belerofonte à Lícia após receber uma acusação falsa contra o herói.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Iobates',
            'categoria': 'Heróis',
            'descricao': 'Rei da Lícia que ordenou a Belerofonte que enfrentasse a Quimera.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Amiclas',
            'categoria': 'Heróis',
            'descricao': 'Rei de Esparta e pai de Jacinto.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Polidectes',
            'categoria': 'Heróis',
            'descricao': 'Rei de Sérifos que exigiu que Perseu trouxesse a cabeça de Medusa.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Díctis',
            'categoria': 'Heróis',
            'descricao': 'Pescador que acolheu Dânae e Perseu após encontrá-los no mar.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Acrísio',
            'categoria': 'Heróis',
            'descricao': 'Rei de Argos que tentou evitar a profecia de que seria morto pelo próprio neto, Perseu.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Androgeu',
            'categoria': 'Heróis',
            'descricao': 'Filho do rei Minos cuja morte provocou a imposição de um tributo sobre Atenas.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Tirésias',
            'categoria': 'Heróis',
            'descricao': 'Adivinho de Tebas que revelou a Odisseu informações importantes para seu retorno a Ítaca.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Eumeu',
            'categoria': 'Heróis',
            'descricao': 'Porqueiro fiel de Odisseu que o acolheu quando ele retornou disfarçado à sua terra.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Telêmaco',
            'categoria': 'Heróis',
            'descricao': 'Filho de Odisseu e Penélope. Ajudou o pai a recuperar o palácio de Ítaca.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Euríloco',
            'categoria': 'Heróis',
            'descricao': 'Companheiro de Odisseu que liderou os homens que comeram o gado sagrado de Hélio.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Elpenor',
            'categoria': 'Heróis',
            'descricao': 'Marinheiro da tripulação de Odisseu que morreu na ilha de Circe e pediu um enterro digno.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Sínon',
            'categoria': 'Heróis',
            'descricao': 'Espião grego que convenceu os troianos a aceitarem o Cavalo de Troia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Laocoonte',
            'categoria': 'Heróis',
            'descricao': 'Sacerdote troiano que tentou alertar seu povo sobre o perigo escondido no Cavalo de Troia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Talo',
            'categoria': 'Heróis',
            'descricao': 'Sobrinho e aprendiz de Dédalo, conhecido por seu talento para invenções.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Polieido',
            'categoria': 'Heróis',
            'descricao': 'Adivinho que orientou Belerofonte a procurar Pégaso para enfrentar a Quimera.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },


        {
            'nome': 'Erínias',
            'categoria': 'Espíritos',
            'descricao': 'Divindades vingadoras que perseguem aqueles que cometem crimes graves, especialmente contra a própria família.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Melíades',
            'categoria': 'Espíritos',
            'descricao': 'Ninfas associadas aos freixos, árvores que nasceram do sangue de Urano.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Curetes',
            'categoria': 'Espíritos',
            'descricao': 'Guerreiros protetores que faziam barulho com seus escudos para esconder o choro de Zeus quando bebê.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Amaltéia',
            'categoria': 'Espíritos',
            'descricao': 'Cabra divina que, em uma das versões, amamentou Zeus durante sua infância em Creta.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Hespérides',
            'categoria': 'Espíritos',
            'descricao': 'Ninfas responsáveis por proteger o jardim onde cresciam as maçãs douradas.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Clio',
            'categoria': 'Espíritos',
            'descricao': 'Musa da História e mãe de Jacinto, segundo a narrativa apresentada no documento.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Zéfiro',
            'categoria': 'Espíritos',
            'descricao': 'Personificação do vento do Oeste. Aparece nos mitos de Jacinto e Psique.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Egina',
            'categoria': 'Espíritos',
            'descricao': 'Ninfa amada por Zeus e filha do deus-rio Asopo.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Calipso',
            'categoria': 'Espíritos',
            'descricao': 'Ninfa filha de Atlas que manteve Odisseu em sua ilha durante anos, oferecendo-lhe a imortalidade.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Cassandra',
            'categoria': 'Espíritos',
            'descricao': 'Princesa e profetisa troiana que recebeu o dom de prever o futuro, mas foi condenada a nunca ser acreditada.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Andrômaca',
            'categoria': 'Espíritos',
            'descricao': 'Princesa troiana e esposa de Heitor, conhecida por seu sofrimento após a queda de Troia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Ifigênia',
            'categoria': 'Espíritos',
            'descricao': 'Filha de Agamêmnon e Clitemnestra, cuja vida foi ameaçada pelo sacrifício exigido por Ártemis.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Helena',
            'categoria': 'Espíritos',
            'descricao': 'Rainha de Esparta cuja ida para Troia com Páris desencadeou a grande guerra entre gregos e troianos.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Penélope',
            'categoria': 'Espíritos',
            'descricao': 'Esposa de Odisseu, conhecida por sua fidelidade e inteligência durante os anos em que aguardou seu retorno.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Ariadne',
            'categoria': 'Espíritos',
            'descricao': 'Princesa de Creta que ajudou Teseu a escapar do Labirinto utilizando um fio. Posteriormente, tornou-se esposa de Dionísio.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Psique',
            'categoria': 'Espíritos',
            'descricao': 'Princesa mortal cuja beleza despertou a inveja de Afrodite. Após enfrentar diversas provas, tornou-se imortal e esposa de Eros.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Medeia',
            'categoria': 'Espíritos',
            'descricao': 'Feiticeira da Cólquida, filha de Eetes, que ajudou Jasão a conquistar o Velocino de Ouro.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Dânae',
            'categoria': 'Espíritos',
            'descricao': 'Princesa de Argos e mãe de Perseu. Foi visitada por Zeus na forma de uma chuva dourada.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Sêmele',
            'categoria': 'Espíritos',
            'descricao': 'Princesa mortal de Tebas e mãe de Dionísio. Morreu ao contemplar Zeus em sua forma divina.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Pasífae',
            'categoria': 'Espíritos',
            'descricao': 'Rainha de Creta e esposa de Minos. Foi vítima de um encantamento que a fez desejar o Touro de Creta.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Hécuba',
            'categoria': 'Espíritos',
            'descricao': 'Rainha de Troia, esposa de Príamo e mãe de diversos personagens troianos.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Glauce',
            'categoria': 'Espíritos',
            'descricao': 'Princesa de Corinto que se tornou noiva de Jasão, provocando a vingança de Medeia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Mérope',
            'categoria': 'Espíritos',
            'descricao': 'Esposa de Sísifo, envolvida no plano utilizado pelo marido para escapar temporariamente do Submundo.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Nausícaa',
            'categoria': 'Espíritos',
            'descricao': 'Princesa dos Feácios que encontrou e ajudou Odisseu após seu naufrágio.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Euricleia',
            'categoria': 'Espíritos',
            'descricao': 'Aia de Odisseu que reconheceu o herói por meio de uma cicatriz quando ele voltou disfarçado.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Filoécio',
            'categoria': 'Espíritos',
            'descricao': 'Servo fiel de Odisseu que o ajudou a enfrentar os pretendentes de Penélope.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Anticleia',
            'categoria': 'Espíritos',
            'descricao': 'Mãe de Odisseu, cuja alma encontrou o filho durante sua visita ao Submundo.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Éolo',
            'categoria': 'Espíritos',
            'descricao': 'Guardião dos ventos que entregou a Odisseu um saco contendo ventos tempestuosos para ajudá-lo a chegar a Ítaca.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Ciclopes',
            'categoria': 'Monstros',
            'descricao': 'Gigantes de um único olho, conhecidos por sua força e habilidade na fabricação de armas divinas.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Brontes',
            'categoria': 'Monstros',
            'descricao': 'Um dos três Ciclopes primordiais, associado à produção do trovão.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Estéropes',
            'categoria': 'Monstros',
            'descricao': 'Ciclope primordial associado à produção do relâmpago.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Arges',
            'categoria': 'Monstros',
            'descricao': 'Ciclope primordial associado à produção do raio.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Hecatônquiros',
            'categoria': 'Monstros',
            'descricao': 'Gigantes com cem braços e cinquenta cabeças, conhecidos por sua força extraordinária.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Coto',
            'categoria': 'Monstros',
            'descricao': 'Um dos três Hecatônquiros, filho de Gaia e Urano.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Briareu',
            'categoria': 'Monstros',
            'descricao': 'Hecatônquiro de cem braços que ajudou os deuses durante a Titanomaquia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Giges',
            'categoria': 'Monstros',
            'descricao': 'Um dos Hecatônquiros que participou da guerra contra os Titãs.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Gigantes',
            'categoria': 'Monstros',
            'descricao': 'Seres poderosos nascidos de Gaia que desafiaram os deuses durante a Gigantomaquia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Tifão',
            'categoria': 'Monstros',
            'descricao': 'Criatura monstruosa de proporções gigantescas, com diversas cabeças de serpente, que desafiou Zeus pelo domínio do cosmos.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Equidna',
            'categoria': 'Monstros',
            'descricao': 'Criatura monstruosa conhecida como mãe de diversos monstros da mitologia grega.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Quimera',
            'categoria': 'Monstros',
            'descricao': 'Monstro com características de leão, cabra e serpente, capaz de lançar fogo pela boca. Foi derrotada por Belerofonte.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Medusa',
            'categoria': 'Monstros',
            'descricao': 'Uma das Górgonas, criatura com serpentes no lugar dos cabelos cujo olhar transformava pessoas em pedra.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Górgonas',
            'categoria': 'Monstros',
            'descricao': 'Três criaturas monstruosas, entre elas Medusa, conhecidas por sua aparência aterrorizante e poderes sobrenaturais.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Minotauro (Astério)',
            'categoria': 'Monstros',
            'descricao': 'Criatura com corpo humano e cabeça de touro, aprisionada por Minos no Labirinto de Creta.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Pégaso',
            'categoria': 'Monstros',
            'descricao': 'Cavalo alado que nasceu do sangue de Medusa. Ajudou Belerofonte a derrotar a Quimera.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Cérbero',
            'categoria': 'Monstros',
            'descricao': 'Cão monstruoso de três cabeças responsável por guardar a entrada do Submundo.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Polifemo',
            'categoria': 'Monstros',
            'descricao': 'Ciclope gigante, filho de Poseidon, que capturou Odisseu e seus companheiros em sua caverna.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Cila',
            'categoria': 'Monstros',
            'descricao': 'Monstro marinho com seis cabeças que devorava marinheiros que passavam perto de seu rochedo.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Caríbdis',
            'categoria': 'Monstros',
            'descricao': 'Criatura marinha que assumia a forma de um enorme redemoinho capaz de engolir embarcações.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Sereias',
            'categoria': 'Monstros',
            'descricao': 'Criaturas que utilizavam seu canto encantador para atrair marinheiros e levá-los à morte.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Harpias',
            'categoria': 'Monstros',
            'descricao': 'Criaturas aladas que atormentavam o adivinho Fineu, roubando ou contaminando seus alimentos.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Píton',
            'categoria': 'Monstros',
            'descricao': 'Serpente monstruosa enviada por Hera para perseguir Leto. Posteriormente, foi derrotada por Apolo.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Delfine',
            'categoria': 'Monstros',
            'descricao': 'Serpente monstruosa que guardou os tendões de Zeus após sua derrota temporária para Tifão.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Dragão do Velocino de Ouro',
            'categoria': 'Monstros',
            'descricao': 'Criatura que guardava o Velocino de Ouro na Cólquida e foi adormecida por Medeia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Touro de Creta',
            'categoria': 'Monstros',
            'descricao': 'Animal extraordinário enviado por Poseidon a Minos, envolvido na origem do Minotauro.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Lestrigões',
            'categoria': 'Monstros',
            'descricao': 'Povo de gigantes canibais que atacou e destruiu quase toda a frota de Odisseu.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Lobos e leões encantados de Circe',
            'categoria': 'Monstros',
            'descricao': 'Animais transformados ou enfeitiçados pela feiticeira, que guardavam sua residência na ilha de Eéia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },

        {
            'nome': 'Serpentes marinhas de Troia',
            'categoria': 'Monstros',
            'descricao': 'Criaturas enviadas contra Laocoonte e seus filhos durante o episódio do Cavalo de Troia.',
            'imagem': 'static/img/personagens/sem-imagem.png'
        },
        
        {
            'nome': 'Alcioneu',
            'categoria': 'Monstros',
            'descricao': 'Gigante nascido de Gaia que enfrentou os deuses na Gigantomaquia e foi derrotado por Héracles.',
            'imagem': 'img/personagens/alcyoneu.jpeg'
        },

        {
            'nome': 'Aves do Estínfalo',
            'categoria': 'Monstros',
            'descricao': 'Aves de penas de bronze que viviam no lago Estínfalo, na Arcádia. Foram afugentadas por Héracles em um de seus doze trabalhos.',
            'imagem': 'img/personagens/aves_do_estinfalo.jpeg'
        },

        {
            'nome': 'Corça de Cerineia',
            'categoria': 'Monstros',
            'descricao': 'Corça de chifres dourados e cascos de bronze, consagrada a Ártemis, que Héracles precisou capturar viva em um de seus trabalhos.',
            'imagem': 'img/personagens/corca_de_serineia.jpeg'
        },

        {
            'nome': 'Crisaor',
            'categoria': 'Monstros',
            'descricao': 'Guerreiro gigante, filho de Poseidon e Medusa, que nasceu junto com Pégaso do sangue da Górgona após ela ser decapitada por Perseu.',
            'imagem': 'img/personagens/crisaor.jpeg'
        },

        {
            'nome': 'Egipan',
            'categoria': 'Espíritos',
            'descricao': 'Ser divino com traços de bode e de peixe que, ao lado de Hermes, ajudou Zeus a recuperar seus tendões durante o confronto com Tifão.',
            'imagem': 'img/personagens/egipan.jpeg'
        },

        {
            'nome': 'Elpis',
            'categoria': 'Espíritos',
            'descricao': 'Personificação da Esperança. Foi a única que permaneceu dentro do vaso de Pandora quando os males se espalharam pelo mundo.',
            'imagem': 'img/personagens/elpis.jpeg'
        },

        {
            'nome': 'Encelado',
            'categoria': 'Monstros',
            'descricao': 'Gigante filho de Gaia que lutou contra os deuses na Gigantomaquia. Segundo a tradição, foi soterrado sob o monte Etna, na Sicília.',
            'imagem': 'img/personagens/encelado.jpeg'
        },

        {
            'nome': 'Eurínome',
            'categoria': 'Titãs',
            'descricao': 'Oceânide, filha de Oceano e Tétis, ligada às águas primordiais. Em algumas tradições, governou o Olimpo antes de Cronos.',
            'imagem': 'img/personagens/eurinome.jpeg'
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
    return Personagem.query.filter_by(
        categoria=categoria
    ).order_by(Personagem.nome.asc()).all()

def atualizar_personagem(nome, novos_dados):
    personagem = Personagem.query.filter_by(nome=nome).first()

    if not personagem:
        return False

    campos_permitidos = [
        "nome",
        "categoria",
        "descricao",
        "imagem",
    ]

    for campo, valor in novos_dados.items():
        if campo in campos_permitidos:
            setattr(personagem, campo, valor)

    db.session.commit()

    return True
