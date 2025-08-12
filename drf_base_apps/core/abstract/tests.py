"""
Abstract test classes for the application.

This module provides abstract classes for testing. If the script is run with 'manage.py',
it uses BaseTestsDjango class from core.abstract.base_tests_django module. Otherwise, it uses BaseTestsLocust
class from core.abstract.base_tests_locust module.

The base define what the type of test will be. BaseTestsDjango tests the endpoints and does the validations.
BaseTestsLocust performs load testing on endpoints, simulates multiple users and measures how the platform is
doing.

Classes:
    - AbstractTest: An abstract test class that inherits from BaseTestsDjango or BaseTestsLocust,
      depending on the script being run.
    - AbstractTestHR: Abstract test class for HR users.
    - AbstractTestCLB: Abstract test class for CLB users.
    - AbstractTestIntranet: Abstract test class for INTRANET users.
"""

from django.contrib.auth.models import Group

from apps.company.models import Company
from apps.employee.models import Employee
from apps.shared.utils_test import generate_random_cnpj
from drf_base_apps.core.abstract.base_tests_django import BaseTestsDjango
from drf_base_apps.core.abstract.constants import GroupChoices
from drf_base_config.settings import (
    GROUP_NAME_CLB,
    GROUP_NAME_HR,
    GROUP_NAME_INTEGRATOR,
    GROUP_NAME_INTRANET,
    GROUP_NAME_NAMU,
)


class BaseAbstractTest(BaseTestsDjango):
    """
    Abstract test class for Django testing.

    This class inherits from BaseTestsDjango and provides a base for testing
    endpoints and performing validations.
    """

    class Meta:
        """Meta class for the application abstract test class."""

        abstract = True


class AbstractTest(BaseAbstractTest):
    """
    Abstract test class for Django testing.

    This class inherits from BaseTestsDjango and provides a base for testing
    endpoints and performing validations.
    """

    is_superuser = False

    def setUp(self):
        """Configura o ambiente de teste."""
        super().setUp()
        cnpj = generate_random_cnpj()
        self.company = self.fake_model_data(Company, 1, cnpj=cnpj)[0]
        if self.group_names:
            groups = Group.objects.filter(name__in=self.group_names)
            self.assertEqual(
                groups.count(),
                len(self.group_names),
                msg="Number of groups does not match number of specified group names",
            )
            self.company.groups.clear()
            self.company.groups.add(*groups)

        self.employee = self.fake_model_data(Employee, 1, company_id=self.company.id, user_id=self.user.id)[0]


class AbstractTestHR(AbstractTest):
    """Classe base para testes de usuários HR."""

    group_names = [GROUP_NAME_HR]


class AbstractTestCLB(AbstractTest):
    """Classe base para testes de usuários CLB."""

    group_names = [GROUP_NAME_CLB]


class AbstractTestIntranet(AbstractTest):
    """Classe base para testes de usuários INTRANET."""

    group_names = [GROUP_NAME_INTRANET]


class AbstractTestNamuIntranet(AbstractTest):
    """Classe base para testes de usuários NAMU INTRANET."""

    group_names = [GROUP_NAME_NAMU, GROUP_NAME_INTRANET]


class AbstractTestNamuIntegration(AbstractTest):
    """Classe base para testes de usuários NAMU INTEGRATOR."""

    group_names = [GROUP_NAME_NAMU, GROUP_NAME_INTEGRATOR]


class AbstractTestNamuCLB(AbstractTest):
    """Classe base para testes de usuários NAMU CLB."""

    group_names = [GROUP_NAME_NAMU, GROUP_NAME_CLB]


class AbstractTestBenefits(AbstractTest):
    """Classe base para testes de usuários BENEFITS e CLB."""

    group_names = [GroupChoices.BENEFITS.value, GROUP_NAME_CLB, GroupChoices.TICKETS.value]
