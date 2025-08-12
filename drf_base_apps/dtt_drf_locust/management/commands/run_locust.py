"""
Standard Locust load test command module.

This module imports classes and methods from other modules to define the standard behavior of load tests using the Locust tool.
It define a main class (BaseTestsLocust) that extends an abstract class (BaseTests) and Locust's SequentialTaskSet class. Additionally, it includes a method to perform a GET request to an API endpoint using an authentication token defined in the TOKEN_TEST environment variable. The stop() method interrupts the execution of the test class if it reaches the maximum limit specified in the max_execution variable.

The Locust interface can be accessed via the URL http://localhost:8089/.

When you open this page, you will see the "Swarm" tab that displays a form to define the number of users (clients) and the arrival rate (hatch rate) that will be used in the simulation.

After filling in this information, click on the "Start swarming" button to start the simulation.

On the "Stop" tab, you can pause or end the simulation.

The "Charts" tab displays real-time graphs showing the performance of the tested application. You can work with different types of charts by selecting the desired options from the drop-down menu.

The "Table" tab displays a table with detailed information about each request sent during the simulation. This feature can be useful for analyzing which routes and endpoints are being most demanded.

The "Errors" tab displays information about errors that occurred while running the simulation. This tab can help you identify and fix problems with your application.

In summary, Locust's interface allows controlling and monitoring the execution of load tests, as well as viewing detailed information about the performance of the tested application.
"""

import argparse
import logging
import os

from django.apps import apps
from django.core.management import BaseCommand
from locust.argument_parser import get_parser, parse_options, setup_parser_arguments


class Command(BaseCommand):
    """Command to run Locust load tests."""

    help = "Runs locust test"
    script_name = "main.py"
    app_name = "dtt_drf_locust"

    def copy_parser_arguments(self, parser, original_parser, excluded_arguments):
        """
        Copy arguments from one parser, excluding the specified ones.

        Args:
            parser: The target parser to copy arguments to.
            original_parser: argparse.ArgumentParser original with arguments to be copied.
            excluded_arguments: List of strings containing the names of arguments to be excluded.

        Returns:
            A new argparse.ArgumentParser with copied arguments, excluding the specified ones.

        """
        # Copia os argumentos do parser original para o novo parser
        for action in original_parser._actions:
            if action.dest not in excluded_arguments:
                parser._add_action(action)

        # Copia as informações de grupos e metadados
        for key, value in vars(original_parser).items():
            if key not in ["_actions", "_optionals"]:
                setattr(parser, key, value)

    def add_arguments(self, parser):
        """Add command line arguments for the Locust command."""
        # Carrega dinamicamente as opções de linha de comando do Locust
        locust_parser = argparse.ArgumentParser(
            description="Script para configurar argumentos do Locust", add_help=False
        )
        setup_parser_arguments(locust_parser)
        self.copy_parser_arguments(parser, locust_parser, excluded_arguments=["version", "v", "h", "-h"])

    def handle(self, *args, **kwargs):
        """Run locust test."""
        command = self.get_locust_command()
        logging.debug(command)

    def create_locust_args_map(self):
        """Create a mapping of Locust argument names to their option strings."""
        locust_args_map = {}
        parser = get_parser()
        store_action_dict = vars(parser)["_option_string_actions"]

        for key, value in store_action_dict.items():
            locust_args_map[value.dest] = key
        return locust_args_map

    def get_locust_command(self):
        """Get the complete Locust command string."""
        return f"locust -f {self.get_locust_dir_path()}{self.get_locust_args()}"

    def get_locust_args(self):
        """Get Locust command line arguments."""
        locust_args = ""
        parsed_opts = parse_options()

        locust_args_map = self.create_locust_args_map()
        for key in dir(parsed_opts):
            if key in ["locustfile", "user_classes"]:
                continue
            value = getattr(parsed_opts, key)
            if value and not key.startswith("_"):
                locust_key = locust_args_map.get(key, key)
                if not locust_key:
                    logging.debug(f"key {key} not found in\n")
                    continue

                if isinstance(value, list):
                    value = " ".join(value)

                if value is True:
                    locust_args += f" {locust_key}"
                else:
                    locust_args += f" {locust_key} {value}"

        return locust_args

    def get_locust_dir_path(self):
        """Get the path to the Locust script file."""
        return os.path.join(apps.get_app_config(self.app_name).path, self.script_name)
