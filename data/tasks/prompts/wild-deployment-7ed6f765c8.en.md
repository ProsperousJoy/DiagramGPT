Model the following as a UML deployment diagram.

# Introduction

Conducting an experiment in a scientific facility requires orchestration of
multiple hardware components, like motors, pumps and power-supplies.
Hardware operators and control system engineers use various software systems
for controlling all the connected devices and ensuring that the whole
infrastructure provides uninterruptible services to its users.

Many systems aiming to facilitate hardware control and maintenance
have been developed [@daneels1999selection]. A common name for these systems is
SCADA, which stands for *Supervisory Control And Data Acquisition*
[@daneels1999scada; @boyer2009].
One of such SCADA systems, the Tango Controls, is extensively used in the National
Synchrotron Radiation Centre
Solaris in Krakow, Poland [@szota2017ontology] as well as in other scientific
facilities.

Tango [@gotz1999tango] is a generic framework for building SCADA systems.
Each piece of hardware is represented as a *device server*, an abstract
object that can be accessed from client applications over the network.
Tango uses OOP paradigm for its data model and characterizes devices with
*attributes* (parameters of the hardware), *commands* (actions the hardware
can perform) and *properties* of the device servers. Tango
supports creating client applications in *Java*, *Python* and *C++*
languages. Tango's middleware layer is built on top of
CORBA[^www-corba-spec] and ZeroMQ[^www-zeromq].
A central MySQL database[^www-mysql] is used to store all registered devices
and their configuration. An overview of Tango architecture is depicted in

[^www-corba-spec]: <https://www.omg.org/spec/CORBA/>
[^www-zeromq]: <http://zeromq.org/>
[^www-mysql]: <https://www.mysql.com/>

![Tango Control System architecture overview.](

During the years of development, Tango has been widely adopted in both science
and automation industry. Constantly growing community contribute
a lot of tools and utilities related to the Tango project.
The core Tango is a free and open source software, released under GPLv3
license.

Whereas it is easy to create a desktop client application, the _web-based
approach to Tango GUI development is still an unexplored area_.
Over the years there were a few attempts to create a framework for development
of web-based Tango applications. Most of proposed solutions have been abandoned
due to e.g. limited extensibility, obsolete dependencies or low interactivity
options. The TangoJS project[^www-tangojs] [@liszcz-msc-thesis-tangojs] aims to
address these problems by being a modular, framework-less system that provides
users with interactive widgets for visualization of the status of the hardware.

[^www-tangojs]: <https://github.com/tangojs>

This paper is aimed to demonstrate how various web technologies can be tied
together to create a generic, graphical application capable of controling Tango
device
servers. The presented approach is build on the TangoJS project
and uses modern
architectural patterns to reliably manage the data flow between a set of
loosely connected UI components that are isolated and independent of each other.

The paper is organized as follows:
Section 2 shows the state of the art of web-based UI development for Tango;
Section 3 gives an overview of the TangoJS system and its core concepts;
Section 4 presents a case study of an application built with TangoJS;
Section 5 discusses the possible deployment strategies for TangoJS-based
applications.
Section 6 concludes the paper and outlines possible directions of further
development.

\ \
