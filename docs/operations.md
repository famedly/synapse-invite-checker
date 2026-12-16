# Operations

## What it needs

| What                             | When                                                                            |
| -------------------------------- | ------------------------------------------------------------------------------- |
| `federation_list_url`            | at start, then when a check finds its copy an hour old or a domain is not in it |
| `gematik_ca_baseurl`: the sub-CA | with every fetch of the list                                                    |
| `gematik_ca_baseurl`: the roots  | at start and once a week                                                        |
| `gematik_ocsp_url`               | with every fetch of the list                                                    |

Synapse reaches them like everything else, through its proxy if it has one,
and must trust their certificates, or the proxy's. A list that needs a client
certificate is the exception: it is fetched directly.

## Endpoints

Only with `tim-type: pro`. Every HTTP listener of Synapse and its workers
answers them; the path needs a route to one. Callers show a Matrix OpenID token or an access token of this
server, as bearer token.

| Path                                     | Answers                                                   |
| ---------------------------------------- | --------------------------------------------------------- |
| `/tim-information`                       | `title`, `description`, `contact`, `version`              |
| `/tim-information/v1/server/isInsurance` | `isInsurance` of `?serverName=`                           |
| `/tim-information/v1/server/findByIk`    | `serverName` of the insurance with `?ikNumber=`, or `404` |

The interface is gematik's
[TiMessengerInformation](https://github.com/gematik/api-ti-messenger/blob/main/src/openapi/TiMessengerInformation.yaml).

## When something fails

| Situation                                              | What users see                                                     |
| ------------------------------------------------------ | ------------------------------------------------------------------ |
| The list cannot be fetched or verified                 | Invites fail with `500`; everything that needs no list keeps going |
| `roots.json` cannot be read                            | Nothing. The known roots stay, the next fetch tries again          |
| The server is ePA, but not in the list as an insurance | Nothing. A warning at start                                        |

The module keeps no older list as a fallback: once its copy is an hour old, a
check needs a new one. The copy stays when looking for an unknown domain
fails. Synapse itself starts without the list.

## Logs

The logger is `synapse_invite_checker`. Above `debug`, its messages name no
user: refusals name the two domains, cleanups the room.

| Log                                                         | Means                                                                                                                                                    |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `The server had an issue retrieving the Federation List: …` | the first fetch at start failed, the cause follows. Expected next to tim-forward-proxy, which can start later than Synapse; the next check fetches again |
| `Unexpected exception during … callback`                    | a check could not be made, most often for lack of the list; trace follows                                                                                |
| `Could not check for new TI root certificates: …`           | `roots.json` not read                                                                                                                                    |
| `Discarding invite between domains: …`                      | a domain is not in the list                                                                                                                              |
| `Discarding invite between insured users of …`              | both are insured persons                                                                                                                                 |
| `Permissions of a user found to be broken …`                | replaced with the default                                                                                                                                |
