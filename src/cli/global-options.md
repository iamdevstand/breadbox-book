# Global options

These options work before or after the command:

```sh
./build.sh --project-root .. build
./build.sh build --project-root ..
```

```bat
build.bat --project-root .. build
build.bat build --project-root ..
```

| Option | Default | Description |
| --- | --- | --- |
| `-p`, `--project-root <PATH>` | Current directory | Your project root. |
| `--manifest-path <PATH>` | `<project-root>/Cargo.toml` | Your `Cargo.toml`. |
| `--config <PATH>` | `<project-root>/breadbox.toml` if it exists | Breadbox config. When absent, defaults are used. |

Breadbox makes these paths absolute. It resolves relative values of `--manifest-path` and
`--config` against the project root. It uses `breadbox.toml` by default only when that file exists.

## Path resolution

| Path | Resolution |
| --- | --- |
| Project root | `--project-root`, else the current directory. Made absolute. |
| Your `Cargo.toml` | `--manifest-path` relative to the project root, else `<project-root>/Cargo.toml`. Made absolute. |
| Config | `--config` relative to the project root, else `<project-root>/breadbox.toml` if it exists, else no config. |
| Output directory | `--out-dir` relative to the project root, default `<project-root>/dist`. |
| Binary path | `<target-directory>/<profile>/<binary-name>[.exe]`. |

Cargo puts build output in a folder named after the Cargo profile. Some profile names share a folder:

| Profile you pass | Folder under `<target-directory>` |
| --- | --- |
| `dev`, `test`, `debug` | `debug` |
| `release`, `bench` | `release` |
| Any other profile | The same name |

So `--profile dev` uses `<target-directory>/debug/` and `--profile release` uses
`<target-directory>/release/`.
