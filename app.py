#!/usr/bin/env python3

import aws_cdk as cdk

from proyecto_cdk.proyecto_cdk_stack import ProyectoCdkStack


app = cdk.App()
ProyectoCdkStack(app, "ProyectoCdkStack")

app.synth()
