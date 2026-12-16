import data
import helpers as helpers

class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Conectado ao servidor Urban Routes")
        else:
            print("Não foi possível conectar ao Urban Routes. Verifique se o servidor está ligado e ainda em execução")

        # test_set_route, test_select_plan, test_fill_phone_number, test_fill_card, test_comment_for_driver, test_order_blanket_and_handkerchiefs, test_order_2_ice_creams e test_car_search_model_appears

    def test_set_route(self):
        # Adicionar em S8
        print("função criada para definir a rota")
        pass

    def test_select_plan(self):
        # Adicionar em S8
        print("função criada para selecionar um plano")
        pass

    def test_fill_phone_number(self):
        # Adicionar em S8
        print("função criada para numero de telefone")
        pass

    def test_fill_card(self):
        # Adicionar em S8
        print("função criada para o cartao")
        pass

    def test_comment_for_driver(self):
        # Adicionar em S8
        print("função criada  para mensagem para o motorista")
        pass

    def test_order_blanket_and_handkerchiefs(self):
        # Adicionar em S8
        print("funcao criada para pedir cobertor e lencos")
        pass

    def test_order_2_ice_creams(self):
        for _ in range(2):
            # Adicionar em S8
            pass

    def test_car_search_model_appears(self):
        # Adicionar em S8
        print("funcao criada para busca de carro aparece")
        pass