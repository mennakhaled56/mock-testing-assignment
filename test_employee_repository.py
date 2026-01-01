import unittest
from unittest.mock import patch, Mock
from employee_repository import EmployeeRepository


class TestEmployeeRepository(unittest.TestCase):

    def setUp(self):
        self.repo = EmployeeRepository("https://fake-api.com/employees")
        self.mock_employees = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"},
        ]

    @patch("requests.get")
    def test_get_employees_success(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = self.mock_employees
        mock_get.return_value = mock_response

        employees = self.repo.get_employees()
        self.assertEqual(len(employees), 3)

    @patch("requests.get")
    def test_get_employees_sorted_by_id(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = self.mock_employees
        mock_get.return_value = mock_response

        employees = self.repo.get_employees()
        ids = [emp["id"] for emp in employees]
        self.assertEqual(ids, [1, 2, 3])

    @patch("requests.get")
    def test_get_employees_failure(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 500
        mock_get.return_value = mock_response

        with self.assertRaises(Exception):
            self.repo.get_employees()


if __name__ == "__main__":
    unittest.main()
