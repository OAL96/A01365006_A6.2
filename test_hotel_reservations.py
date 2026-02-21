"""Pruebas Unitarias para hotel_reservations.py"""

import unittest
from unittest.mock import patch, mock_open
from hotel_reservations import Hotel, Reservacion, Cliente, Utilidades


class TestUtilidades(unittest.TestCase):
    """Test Cases de Utilidades para manejar archivos."""

    def test_cargar_datos_archivo_no_encontrado(self):
        """Cargar datos cuando el archivo no existe."""
        with patch('os.path.exists', return_value=False):
            resultado = Utilidades.cargar_datos('dummy.json')
            self.assertEqual(resultado, [])

    def test_cargar_datos_json_invalido(self):
        """Cargar datos con archivo JSON corrupto."""
        with patch('os.path.exists', return_value=False):
            with patch('builtins.open', mock_open(read_data='{invalid_json')):
                resultado = Utilidades.cargar_datos('dummy.json')
                self.assertEqual(resultado, [])


class TestHotel(unittest.TestCase):
    """Test Cases para la clase Hotel."""

    @patch('hotel_reservations.Utilidades.cargar_datos')
    @patch('hotel_reservations.Utilidades.guardar_datos')
    def test_crear_hotel(self, mock_guardar, mock_cargar):
        """Test para crear un hotel."""
        mock_cargar.return_value = []
        hotel = Hotel.crear_hotel('12AR', 'Hotel Q', 'Guadalajara', 25)
        self.assertEqual(hotel.id_hotel, '12AR')
        mock_guardar.assert_called_once()

    @patch('hotel_reservations.Utilidades.cargar_datos')
    def test_crear_hotel_duplicado(self, mock_cargar):
        """Test para crear un hotel duplicado."""
        mock_cargar.return_value = [{'id_hotel': '12AR',
                                     'nombre': 'Hotel B',
                                     'ciudad': 'Toluca',
                                     'cuartos': 15}]
        hotel = Hotel.crear_hotel('12AR', 'Hotel M', 'Guadalajara', 25)
        self.assertIsNone(hotel)

    @patch('hotel_reservations.Utilidades.cargar_datos')
    @patch('hotel_reservations.Utilidades.guardar_datos')
    def test_borrar_hotel(self, mock_guardar, mock_cargar):
        """Test para borrar un hotel."""
        mock_cargar.return_value = [{'id_hotel': '12AR', 'cuartos': 15}]
        Hotel.borrar_hotel('12AR')
        args, _ = mock_guardar.call_args
        self.assertEqual(args[1], [])

    @patch('hotel_reservations.Utilidades.cargar_datos')
    def test_borrar_hotel_no_econtrado(self, mock_cargar):
        """Test para borrar un hotel no existente."""
        mock_cargar.return_value = []
        Hotel.borrar_hotel('12ST')

    @patch('hotel_reservations.Utilidades.cargar_datos')
    def test_mostrar_info_hotel(self, mock_cargar):
        """Test para mostrar información del hotel."""
        mock_cargar.return_value = [{'id_hotel': '12AR',
                                     'nombre': 'Hotel B',
                                     'ciudad': 'Toluca',
                                     'cuartos': 15}]
        info = Hotel.mostrar_info_hotel('12AR')
        self.assertEqual(info['nombre'], 'Hotel B')

    @patch('hotel_reservations.Utilidades.cargar_datos')
    @patch('hotel_reservations.Utilidades.guardar_datos')
    def test_modificar_info_hotel(self, mock_guardar, mock_cargar):
        """Test para modificar información del hotel."""
        mock_cargar.return_value = [{'id_hotel': '12AR',
                                     'nombre': 'Hotel B',
                                     'ciudad': 'Toluca',
                                     'cuartos': 15}]
        Hotel.modificar_info_hotel('12AR', nombre='Hotel M')
        args, _ = mock_guardar.call_args
        self.assertEqual(args[1][0]['nombre'], 'Hotel M')


class TestReservacion(unittest.TestCase):
    """Test Cases para la clase Reservacion."""

    @patch('hotel_reservations.Utilidades.cargar_datos')
    @patch('hotel_reservations.Utilidades.guardar_datos')
    def test_crear_reservacion(self, mock_guardar, mock_cargar):
        """"Test para crear una reservación."""
        mock_cargar.return_value = []
        res = Reservacion.crear_reservacion('R1', 'C1', '12AR')
        self.assertIsNotNone(res)
        mock_guardar.assert_called()

    @patch('hotel_reservations.Utilidades.cargar_datos')
    def test_crear_reservacion_duplicada(self, mock_cargar):
        """Test para crear una reservacion duplicada."""
        mock_cargar.return_value = [{'id_reservacion': 'R1',
                                     'id_cliente': 'C2',
                                     'id_hotel': '12ST'}]
        res = Reservacion.crear_reservacion('R1',
                                            'C3',
                                            '12DY')
        self.assertIsNone(res)

    @patch('hotel_reservations.Utilidades.cargar_datos')
    @patch('hotel_reservations.Utilidades.guardar_datos')
    def test_cancelar_reservacion(self, mock_guardar, mock_cargar):
        """Test para cancelar una reservación."""
        mock_cargar.side_effect = [
            [{'id_reservacion': 'R1', 'id_hotel': '12AR'}],
            [{'id_hotel': '12AR', 'cuartos': 0}]
        ]
        Reservacion.cancelar_reservacion('R1')
        self.assertTrue(mock_guardar.called)

    @patch('hotel_reservations.Utilidades.cargar_datos')
    def test_cancelar_reservacion_no_encontrado(self, mock_cargar):
        """Test para cancelar una reservación no encontrado."""
        mock_cargar.return_value = []
        Reservacion.cancelar_reservacion('R4')


class TestCliente(unittest.TestCase):
    """Test Cases para la clase Cliente."""

    @patch('hotel_reservations.Utilidades.cargar_datos')
    @patch('hotel_reservations.Utilidades.guardar_datos')
    def test_crear_cliente(self, mock_guardar, mock_cargar):
        """Test para crear un cliente."""
        mock_cargar.return_value = []
        cliente = Cliente.crear_cliente('C1', 'Oscar', '3456789123')
        self.assertEqual(cliente.nombre, 'Oscar')
        mock_guardar.assert_called()

    @patch('hotel_reservations.Utilidades.cargar_datos')
    def test_crear_cliente_duplicado(self, mock_cargar):
        """Test para crear una reservacion duplicada."""
        mock_cargar.return_value = [{'id_cliente': 'C1',
                                     'nomBre': 'Juan',
                                     'telefono': '1234567'}]
        c = Cliente.crear_cliente('C1', 'Paco', '2345678')
        self.assertIsNone(c)

    @patch('hotel_reservations.Utilidades.cargar_datos')
    @patch('hotel_reservations.Utilidades.guardar_datos')
    def test_borrar_cliente(self, mock_guardar, mock_cargar):
        """Test para eliminar un cliente."""
        mock_cargar.return_value = [{'id_cliente': 'C1',
                                     'nombre': 'Oscar',
                                     'telefono': '3456789123'}]
        Cliente.borrar_cliente('C1')
        args, _ = mock_guardar.call_args
        self.assertEqual(args[1], [])

    @patch('hotel_reservations.Utilidades.cargar_datos')
    def test_borrar_cliente_no_encontrado(self, mock_cargar):
        """Test para cancelar una reservación no encontrado."""
        mock_cargar.return_value = []
        Cliente.borrar_cliente('C4')

    @patch('hotel_reservations.Utilidades.cargar_datos')
    def test_mostrar_info_cliente(self, mock_cargar):
        """Test de mostrar información del cliente."""
        mock_cargar.return_value = [{'id_cliente': 'C1',
                                     'nombre': 'Oscar'}]
        res = Cliente.mostrar_info_cliente('C1')
        self.assertEqual(res['nombre'], 'Oscar')

    @patch('hotel_reservations.Utilidades.cargar_datos')
    @patch('hotel_reservations.Utilidades.guardar_datos')
    def test_modificar_info_cliente(self, mock_guardar, mock_cargar):
        """Test para modificar datos del cliente."""
        mock_cargar.return_value = [{'id_cliente': 'C1',
                                     'nombre': 'Juan'}]
        Cliente.modificar_info_cliente('C1', nombre='Paco')
        args, _ = mock_guardar.call_args
        self.assertEqual(args[1][0]['nombre'], 'Paco')


if __name__ == '__main__':
    unittest.main()
