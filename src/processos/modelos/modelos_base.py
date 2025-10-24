class ModelosBase:
    """
    Classe base para modelos utilizados nos processos.

    A classe ModelosBase serve como uma estrutura fundamental para a criação de modelos
    que serão utilizados em diferentes processos dentro do framework. Ela pode ser estendida
    por classes filhas que implementam modelos específicos.

    Atributos:
    - id_modelo (int): Identificador único do modelo.
    - nome_modelo (str): Nome do modelo.
    - descricao (str): Descrição do modelo.

    Métodos:
    - validar_modelo: Método para validar as entradas do modelo.
    - aplicar_modelo: Método para aplicar o modelo a um conjunto de dados.
    """

    def __init__(self, id_modelo, nome_modelo, descricao):
        self.id_modelo = id_modelo
        self.nome_modelo = nome_modelo
        self.descricao = descricao

    def validar_modelo(self):
        """
        Valida as entradas do modelo.
        
        Este método deve ser implementado nas classes filhas para garantir que os dados
        de entrada estejam corretos e prontos para serem processados.
        """
        raise NotImplementedError("Este método deve ser implementado na classe filha.")

    def aplicar_modelo(self, dados):
        """
        Aplica o modelo a um conjunto de dados.

        Args:
            dados (any): Dados aos quais o modelo será aplicado.

        Returns:
            any: Resultado da aplicação do modelo.
        """
        raise NotImplementedError("Este método deve ser implementado na classe filha.")