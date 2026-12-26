# Runtime dependencies component

`[components.runtime-dependencies]` declares runtime dependency checks for Windows installers.

| Property | Value |
| --- | --- |
| Supported formats | Windows formats |

Each check is configured under `[components.runtime-dependencies.checks.<id>]`.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `label` | string | Check id | Human-readable dependency name used by the default message. |
| `message` | string | Generated | Message shown when the dependency is missing. |
| `url` | string | None | `https://` URL appended to the default message as install guidance. |
| `registry` | array of tables | Required | Registry probes. Must not be empty. |

`message` and `label` must not be empty or contain surrounding whitespace or control characters.
When `message` is omitted, Breadbox uses `<label> is required.` and appends
` Please install it from <url>, then run this installer again.` when `url` is set.

## Registry probes

Each `[[components.runtime-dependencies.checks.<id>.registry]]` entry probes one registry value.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `root` | string | Required | Concrete registry root (`hkcr`, `hkcu`, `hklm`, `hku` and 32/64 variants). `hka*` and `hkcc*` are not allowed. |
| `subkey` | string | Required | Registry subkey path. |
| `name` | string | Required | Registry value name. |
| `reject` | string | None | If set, the probe fails when the value equals this string. |

Probe text values must not be empty or contain surrounding whitespace or control characters.
`reject` must not contain `"`.
`root` must be concrete: `hka*` is only valid for install registry values and `hkcc*` cannot be used
for registry probes.

Probes in one check are OR'ed: the check passes when any probe finds a matching value. Checks are
AND'ed: installation continues only when every configured check passes.

A probe passes when the named registry string value exists and is not empty. If `reject` is set, the
value must also be different from `reject`.

## Example

```toml
[components.runtime-dependencies.checks.webview2]
label = "Microsoft Edge WebView2 Runtime"
url = "https://go.microsoft.com/fwlink/p/?LinkId=2124703"

[[components.runtime-dependencies.checks.webview2.registry]]
root = "hklm"
subkey = 'SOFTWARE\Microsoft\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}'
name = "pv"
reject = "0.0.0.0"

[[components.runtime-dependencies.checks.webview2.registry]]
root = "hklm32"
subkey = 'SOFTWARE\Microsoft\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}'
name = "pv"
reject = "0.0.0.0"

[[components.runtime-dependencies.checks.webview2.registry]]
root = "hkcu"
subkey = 'SOFTWARE\Microsoft\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}'
name = "pv"
reject = "0.0.0.0"
```
