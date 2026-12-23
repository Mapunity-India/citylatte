# Fixtures

Sample payloads from the resilience platform, kept so a session can build and test the resilience
page without reaching the live endpoint — the sandbox cannot reach `resilience.mapunity.com`.

**These are fixtures, not data.** They are a snapshot of one city at one moment. Nothing in this
repository renders from them, and nothing should: the page fetches
`/api/city/bengaluru-south.json` at run time. A fixture that drifts into being a data source is the
archival snapshot this project set out to be rid of.

| file | what it is |
|---|---|
| `bengaluru-south-2026-12-22.json` | the platform's output for Bengaluru South, schema 1, built 22 Dec 2026 07:34 IST — the payload the resilience page was built against, including the `advisories` block |

To use one, intercept the API request in the browser rather than pointing the page at the file:

    page.route('**/api/city/bengaluru-south.json',
               lambda r: r.fulfill(status=200, content_type='application/json',
                                   body=open(path).read(),
                                   headers={'Access-Control-Allow-Origin': '*'}))
