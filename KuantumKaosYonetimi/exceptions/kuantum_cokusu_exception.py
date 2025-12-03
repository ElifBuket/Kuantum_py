class KuantumCokusuException(Exception):
    def __init__(self, id):
        super().__init__(f"Nesne patladı: {id}")
