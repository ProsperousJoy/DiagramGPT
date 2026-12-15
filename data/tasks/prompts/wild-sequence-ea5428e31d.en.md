Model the following as a UML sequence diagram.

### Low Level Design

The low level design consists of the following components:


1. The user makes Http GET or POST request to the REST API which goes to RouteController
2. The controller runs basic validations on the input parameters like:

- source, destination & hops are required in get requests
- source & destination cannot be the same & landmarks cannot be empty or contain the source or destination

3. The controller calls PlayersLocatorService with appropriate parameters
4. PlayersLocatorService calls InMemoryGraph, providing values for edges & vertices alongwith weights
5. InMemoryGraph validates the incoming values for edges & vertices of the graph
6. InMemoryGraph checks whether the graph already exists in the memory, if not, it creates a new in memory graph with provided values of edges, vertices & weights.
7. InMemoryGraph returns the graph object to PlayersLocatorService
8. PlayersLocatorService runs business validations like:

- Hops should not be negative
- Source, destination & landmarks should exist in the vertices of the in memory graph

9. Validation results are returned to PlayersLocatorService
10. PlayersLocatorService call GraphService to find the requested routes & weights based on input parameters
11. GraphService returns routes with weights as result
12. Resulting list of routes with weights is mapped to API response model
13. The response model is returned to the RouteController
14. The RouteController validates the response model
15. If the response model is valid, it is returned as JSON wrapped in API Action Result, otherwise ProblemDetails JSON is returned with appropriate details for any error, exception, invalid inputs or no route found for given valid inputs
