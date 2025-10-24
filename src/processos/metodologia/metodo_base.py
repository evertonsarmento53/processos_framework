class MetodoBase:
    """
    Classe base para aplicar metodologias em processos.

    A classe MetodoBase fornece uma estrutura para a implementação de metodologias específicas
    que podem ser aplicadas em processos de dados. As subclasses devem implementar o método
    `executar_metodo` para definir a lógica específica da metodologia.

    Atributos:
        id_metodo (str): Identificador único do método.
        descricao (str): Descrição do método.
    """

    def __init__(self, id_metodo: str, descricao: str):
        """
        Inicializa a classe MetodoBase.

        Args:
            id_metodo (str): Identificador único do método.
            descricao (str): Descrição do método.
        """
        self.id_metodo = id_metodo
        self.descricao = descricao

    def executar_metodo(self):
        """
        Método abstrato que deve ser implementado pelas subclasses.

        Este método deve conter a lógica específica da metodologia a ser aplicada.
        """
        raise NotImplementedError("Subclasses devem implementar este método.")