Model the following as a UML activity diagram.

#### Automation with an Operator

The automation part of the mesh is optional. When no automation is provided, the required proxy and translator elements must be started and maintained by some other means. However, in the context of Kubernetes, an Operator pattern enables an automated enhancement and management of applications.

![Automation with an Operator in a Kubernetes Environment](diagrams/component/automation-architecture.puml){#fig:automation_architecture width=70%}

The Operator (application lifecycle manager, see {@sec:definitions}) in {@fig:automation_architecture} watches the Kubernetes API for changes. When deployments or services are created, the Operator enhances the respective elements. "Enhancing" means that additional containers are injected into a deployment as sidecars. The additional containers contain the proxy and the translator. While the proxy manages incoming and outgoing communication, the translator manages the transformation of credentials from and to the DSL.


To determine if an object is relevant for the automation, the operator uses the logic shown in {@fig:automation_relevant_parts}. If the object in question is not a deployment (or any other deployable resource, like a "Stateful Set" or "Daemon Set") or a service, then it is not relevant for the mesh. If the object is not configured to be part of the mesh, then the automation ends here as well.

![Automated Enhancement of a Deployment and a Service. If the Operator decides that an object is relevant (see {@fig:automation_relevant_parts}), the object is enhanced depending on its type.](diagrams/sequences/automation-process.puml){#fig:automation_process short-caption="Automated Enhancement of a Deployment and a Service" width=70%}

The sequence that enhances deployments and services is shown in {@fig:automation_process}. The operator registers a "watcher" for deployments and services with the Kubernetes API. Whenever a deployment or a service is created or modified, the operator receives a notification. Then, the operator checks if the object in question "is relevant" by checking if it should be part of the authentication mesh. This participation can be configured — in the example of Kubernetes — via annotations, labels, or any other means of configuration. If the object is relevant, the operator injects sidecars into the deployment or reconfigures the service to use the injected proxy as the target for the network communication.

If the automation engine encounters errors, it relies on Kubernetes to perform actions to reach a meaningful state. Since the engine runs on Kubernetes, if any operational errors occur, the application is restarted by Kubernetes. Logging is essential to find such errors. If deployments and services cannot be modified, the operator shall try again in the next reconciliation cycle.
