Model the following as a UML use case diagram.

## The solution

Simplified logical overview says there are two involved parties,
`Sender` and `Receiver`, and the do only two simple things `Post` or `Get`.
The Sender `Post` a `hot_potato` (aka some secret info) and a `secret_password` to encrypt/decrypt it.
The `System` returns a `unique_id` where the hot_potato can be retrieved.
Senders gives the ID and secret_password to the Receiver which unlocks and deletes the hot_potato.


The implementation is written as a `Sinatra` webapp with class `PotatoCollection` including `Singleton` to initialize a in-memory hash where the `unique_id` is the hash key and the values is another hash:

```ruby
{msg: encrypted, salt: salt, iv: iv, ttl: end_of_life}
```

The PotatoCollection initialize also starts a asynchronous `SuckerPunch::Job` background job which every 60 seconds calls the `PotatoCollection.check_ttl` method to delete all hot_potatoes where ttl has run out.

![diagrams/hot_potato-class/hot_potato-class_diagram.png](diagrams/hot_potato-class/hot_potato-class_diagram.png)
