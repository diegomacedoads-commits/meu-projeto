
# ==========================================================
# SISTEMA DE MÚSICAS E PLAYLISTS - POO EM PYTHON
# ==========================================================
#
# Projeto desenvolvido utilizando Programação Orientada
# a Objetos (POO).
#
# O sistema possui:
# - Classe Musica
# - Classe Playlist
# - Favoritos
# - Duração total
# - Listagem de músicas
# - Listagem de playlists
#
# Conceitos aplicados:
# - Classes
# - Objetos
# - Métodos
# - Encapsulamento
# - Property
# - Métodos de classe
# - Composição
# - Validação com isinstance()
# ==========================================================


# ==========================================================
# CLASSE MUSICA
# ==========================================================
#
# Esta classe representa músicas do sistema.
#
# Cada objeto criado será uma música diferente.
#
# Exemplo:
# musica_1
# musica_2
# musica_3
#
# Conceitos:
# - Classe
# - Objetos
# - Encapsulamento
# - Método especial
# - Property
# - Método de classe
# ==========================================================

class Musica:

    # ======================================================
    # LISTA DE CLASSE
    # ======================================================
    #
    # Armazena todas as músicas criadas no sistema.
    #
    # Essa lista pertence à classe Musica.
    #
    # Exemplo:
    # Musica.musicas
    # ======================================================
    musicas = []

    # ======================================================
    # MÉTODO CONSTRUTOR
    # ======================================================
    #
    # O __init__ executa automaticamente quando
    # um objeto da classe é criado.
    #
    # self -> representa o próprio objeto atual.
    #
    # title() -> primeira letra maiúscula
    # upper() -> texto em maiúsculo
    # ======================================================
    def __init__(self, titulo, artista, genero, duracao):

        # Título formatado
        self._titulo = titulo.title()

        # Artista formatado
        self._artista = artista.title()

        # Gênero em maiúsculo
        self._genero = genero.upper()

        # Duração da música
        self._duracao = duracao

        # Toda música começa como não favorita
        self._favorita = False

        # Adiciona automaticamente a música
        # na lista geral do sistema
        Musica.musicas.append(self)

    # ======================================================
    # MÉTODO ESPECIAL __str__
    # ======================================================
    #
    # Controla como o objeto aparece no print().
    #
    # Exemplo:
    # Tempo Perdido | Legião Urbana | ROCK
    # ======================================================
    def __str__(self):
        return f"{self._titulo} | {self._artista} | {self._genero}"

    # ======================================================
    # PROPERTY FAVORITA
    # ======================================================
    #
    # Permite acessar:
    #
    # musica.favorita
    #
    # sem precisar usar:
    #
    # musica.favorita()
    #
    # Operador ternário:
    #
    # Se favorita -> ⭐
    # Senão -> ☆
    # ======================================================
    @property
    def favorita(self):
        return "⭐" if self._favorita else "☆"

    # ======================================================
    # ALTERNAR FAVORITA
    # ======================================================
    #
    # O operador NOT inverte:
    #
    # False -> True
    # True -> False
    # ======================================================
    def alternar_favorita(self):
        self._favorita = not self._favorita

    # ======================================================
    # MÉTODO DE CLASSE
    # ======================================================
    #
    # @classmethod transforma o método em
    # método da classe.
    #
    # cls -> representa a própria classe Musica.
    #
    # Esse método lista todas as músicas.
    # ======================================================
    @classmethod
    def listar_musicas(cls):

        # Cabeçalho da tabela
        print(f"\n{'TÍTULO'.ljust(25)} | {'ARTISTA'.ljust(20)} | {'GÊNERO'.ljust(15)} | {'DURAÇÃO'.ljust(10)} | {'FAV'}")

        # Linha separadora
        print("-" * 95)

        # Percorre todas as músicas cadastradas
        for musica in cls.musicas:

            # Exibe músicas formatadas
            print(
                f"{musica._titulo.ljust(25)} | "
                f"{musica._artista.ljust(20)} | "
                f"{musica._genero.ljust(15)} | "
                f"{str(musica._duracao).ljust(10)} | "
                f"{musica.favorita}"
            )


# ==========================================================
# CLASSE PLAYLIST
# ==========================================================
#
# Esta classe representa playlists.
#
# A playlist:
# - armazena músicas
# - possui status
# - calcula duração total
# - lista músicas
#
# Conceito importante:
# COMPOSIÇÃO
#
# Playlist contém objetos da classe Musica.
# ==========================================================

class Playlist:

    # ======================================================
    # LISTA DE CLASSE
    # ======================================================
    #
    # Guarda todas as playlists criadas.
    # ======================================================
    playlists = []

    # ======================================================
    # MÉTODO CONSTRUTOR
    # ======================================================
    #
    # Cria uma playlist com:
    # - nome
    # - lista vazia
    # - status desativado
    # ======================================================
    def __init__(self, nome):

        # Nome da playlist formatado
        self._nome = nome.title()

        # Lista interna de músicas
        self._musicas = []

        # Playlist começa desativada
        self._ativa = False

        # Adiciona playlist na lista geral
        Playlist.playlists.append(self)

    # ======================================================
    # MÉTODO ESPECIAL __str__
    # ======================================================
    #
    # Define como a playlist aparece no print().
    # ======================================================
    def __str__(self):
        return f"Playlist: {self._nome}"

    # ======================================================
    # PROPERTY ATIVA
    # ======================================================
    #
    # Retorna:
    #
    # ✅ -> ativa
    # ❌ -> desativada
    # ======================================================
    @property
    def ativa(self):
        return "✅" if self._ativa else "❌"

    # ======================================================
    # ALTERNAR ESTADO
    # ======================================================
    #
    # Liga/desliga a playlist.
    # ======================================================
    def alternar_estado(self):
        self._ativa = not self._ativa

    # ======================================================
    # ADICIONAR MÚSICA
    # ======================================================
    #
    # Adiciona músicas na playlist.
    #
    # isinstance() valida se o objeto pertence
    # à classe Musica.
    # ======================================================
    def adicionar_musica(self, musica):

        # Verifica se o objeto é do tipo Musica
        if isinstance(musica, Musica):

            # Adiciona na playlist
            self._musicas.append(musica)

        else:
            print("Erro: só é possível adicionar objetos do tipo Musica.")

    # ======================================================
    # REMOVER MÚSICA
    # ======================================================
    #
    # Remove música pelo título.
    #
    # lower() evita problemas com:
    # - letras maiúsculas
    # - letras minúsculas
    # ======================================================
    def remover_musica(self, titulo):

        # Percorre músicas da playlist
        for musica in self._musicas:

            # Compara títulos
            if musica._titulo.lower() == titulo.lower():

                # Remove música encontrada
                self._musicas.remove(musica)

                print(f'Música "{musica._titulo}" removida da playlist.')

                return

        # Caso não encontre
        print("Música não encontrada.")

    # ======================================================
    # DURAÇÃO TOTAL
    # ======================================================
    #
    # Soma a duração de todas as músicas.
    #
    # sum() -> realiza a soma automática
    # ======================================================
    def duracao_total(self):

        # Soma duração de cada música
        return sum(m._duracao for m in self._musicas)

    # ======================================================
    # LISTAR MÚSICAS DA PLAYLIST
    # ======================================================
    #
    # Exibe:
    # - nome da playlist
    # - status
    # - músicas cadastradas
    # ======================================================
    def listar_musicas_da_playlist(self):

        # Nome da playlist
        print(f"\nPlaylist: {self._nome}")

        # Status
        print(f"Status: {self.ativa}")

        # Linha separadora
        print("-" * 70)

        # Verifica se a playlist está vazia
        if not self._musicas:

            print("Nenhuma música cadastrada nesta playlist.")
            return

        # Cabeçalho
        print(f"{'TÍTULO'.ljust(25)} | {'ARTISTA'.ljust(20)} | {'FAV'}")

        print("-" * 70)

        # Percorre músicas da playlist
        for musica in self._musicas:

            # Exibe dados formatados
            print(
                f"{musica._titulo.ljust(25)} | "
                f"{musica._artista.ljust(20)} | "
                f"{musica.favorita}"
            )

    # ======================================================
    # MÉTODO DE CLASSE
    # ======================================================
    #
    # Lista todas as playlists criadas.
    # ======================================================
    @classmethod
    def listar_playlists(cls):

        # Cabeçalho
        print(f"\n{'PLAYLIST'.ljust(25)} | {'QTD MÚSICAS'.ljust(15)} | STATUS")

        # Linha separadora
        print("-" * 70)

        # Percorre playlists cadastradas
        for playlist in cls.playlists:

            # Exibe playlists formatadas
            print(
                f"{playlist._nome.ljust(25)} | "
                f"{str(len(playlist._musicas)).ljust(15)} | "
                f"{playlist.ativa}"
            )


# ==========================================================
# CRIANDO MÚSICAS
# ==========================================================
#
# Aqui criamos objetos da classe Musica.
#
# Cada música criada:
# - vira um objeto
# - entra automaticamente em Musica.musicas
# ==========================================================

musica_1 = Musica('tempo perdido', 'legião urbana', 'rock', 5)

musica_2 = Musica('evidências', 'chitãozinho e xororó', 'sertanejo', 4)

musica_3 = Musica('billie jean', 'michael jackson', 'pop', 5)

musica_4 = Musica('navegantes da ilusão', 'mato seco', 'reggae', 5)

musica_5 = Musica('Filho do leão', 'Planta e Raiz', 'reggae', 4)

musica_6 = Musica('Jesus chorou', 'Racionais Mcs', 'Rap', 5)

musica_7 = Musica('Oitavo anjo', 'Dexter', 'Rap', 4)

musica_8 = Musica('Calice', 'Trilha sonora gueto', 'Rap', 5)

musica_9 = Musica('Big poppa', 'Notorious big', 'Hip hop', 4)

musica_10 = Musica('Gangstas paradise', 'Coolio', 'Hip hop', 5)


# ==========================================================
# FAVORITANDO MÚSICAS
# ==========================================================
#
# alternar_favorita() inverte:
#
# False -> True
# ==========================================================

musica_1.alternar_favorita()
musica_3.alternar_favorita()
musica_4.alternar_favorita()
musica_7.alternar_favorita()
musica_9.alternar_favorita()
musica_10.alternar_favorita()


# ==========================================================
# CRIANDO PLAYLIST
# ==========================================================
#
# Cria uma playlist chamada:
# "Rock Para Estudar"
# ==========================================================

playlist_rock = Playlist(' musicas Diego')


# ==========================================================
# ATIVANDO PLAYLIST
# ==========================================================
#
# alternar_estado() muda:
#
# False -> True
# ==========================================================

playlist_rock.alternar_estado()


# ==========================================================
# ADICIONANDO MÚSICAS
# ==========================================================
#
# Aqui acontece a COMPOSIÇÃO:
#
# Playlist contém objetos da classe Musica.
# ==========================================================

playlist_rock.adicionar_musica(musica_1)
playlist_rock.adicionar_musica(musica_2)
playlist_rock.adicionar_musica(musica_3)
playlist_rock.adicionar_musica(musica_4)
playlist_rock.adicionar_musica(musica_5)
playlist_rock.adicionar_musica(musica_6)
playlist_rock.adicionar_musica(musica_7)
playlist_rock.adicionar_musica(musica_8)
playlist_rock.adicionar_musica(musica_9)
playlist_rock.adicionar_musica(musica_10)


# ==========================================================
# TESTES DO SISTEMA
# ==========================================================

# Lista todas as músicas cadastradas
Musica.listar_musicas()

# Lista músicas da playlist
playlist_rock.listar_musicas_da_playlist()

# Exibe duração total da playlist
print("\nDuração total da playlist:", playlist_rock.duracao_total(), "minutos")

# Lista todas as playlists cadastradas
Playlist.listar_playlists()
