import pytest

@pytest.mark.listo
    def test_sumar_listo():
        assert operaciones.sumar(1,3) == 4

    def test_estructura_dicc():
        
        data={"nombre":"Luisa", "edad":34}

        assert "nombre" in data
        assert "edad" in data
        
        assert isinstance (data["nombre"],str)
        assert isinstance (data["edad"],int)


    def test_estructura_list():
        
        items =[{"id":1,"id":2}]

        assert all("id" in item for item in items)