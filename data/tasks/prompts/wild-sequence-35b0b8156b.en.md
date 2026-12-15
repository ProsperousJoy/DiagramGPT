Model the following as a UML sequence diagram.

#### Protocol Flow

The following diagram shows the abstract OAuth 2.1 protocol flow.


Abstract is to be taken literally here as the description of the steps of the protocol flow is very difficult to understand: 

1. First the client requests authorization from the resource owner. 
2. Next the resource owner grants authorization to the requesting client. After successful authorization by the resource owner the client receives an authorization grant, which is a credential representing the resource owner's authorization. This is expressed by the concrete authorization grant type (protocol flow variant) described in the following sections.
3. The client requests an access token by authenticating with the authorization server and by presenting the authorization grant
4. The authorization server authenticates the client and validates the authorization grant, and if valid, issues an access token.
5. The client requests the protected resource from the resource server and authenticates by presenting the access token.
6. The resource server validates the access token, and if valid, serves the requested information.

This becomes clearer if we look at the concrete protocol flow variants, called the _authorization grants_.
