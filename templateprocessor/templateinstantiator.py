"""
Template Instantiator.

This module is responsible for instantiating Mako templates using the provided data.
"""

from templateprocessor.iv import InterfaceView
from templateprocessor.dv import DeploymentView
from templateprocessor.so import SystemObjectType
from templateprocessor.requirementreader import Requirement
from typing import Dict, List
from mako.template import Template


class TemplateInstantiator:
    """
    Instantiator of Mako templates
    """

    system_object_types: Dict[str, SystemObjectType]
    values: Dict[str, str]
    interface_view: InterfaceView
    deployment_view: DeploymentView
    requirements: List[Requirement]
    output_directory: str
    interface_view_path: str
    deployment_view_path: str

    def __init__(
        self,
        interface_view: InterfaceView,
        deployment_view: DeploymentView,
        system_object_types: Dict[str, SystemObjectType],
        values: Dict[str, str],
        requirements: List[Requirement],
        output_directory: str = "",
        interface_view_path: str = "",
        deployment_view_path: str = "",
    ):
        self.system_object_types = system_object_types
        self.interface_view = interface_view
        self.deployment_view = deployment_view
        self.values = values
        self.requirements = requirements
        self.output_directory = output_directory
        self.interface_view_path = interface_view_path
        self.deployment_view_path = deployment_view_path

    def instantiate(self, template: str, context_directory: str) -> str:
        mako_template = Template(text=template, module_directory=context_directory)

        context = {
            "system_object_types": self.system_object_types,
            "interface_view": self.interface_view,
            "deployment_view": self.deployment_view,
            "values": self.values,
            "requirements": self.requirements,
            "output_directory": self.output_directory,
            "interface_view_path": self.interface_view_path,
            "deployment_view_path": self.deployment_view_path,
        }

        instantiated_text = str(mako_template.render(**context))
        return instantiated_text
