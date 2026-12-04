# Experimental media inventory and R2 transfers

This script is independent of AI Studio. Use Python 3.10 or newer and install `boto3` and `PyYAML` in a local virtual environment outside the synchronized workspace. Activate that environment before running the `python3` commands below, or invoke its Python executable explicitly. The system `python3` may not have these packages even when a separate environment does. The workspace root is the directory containing this `scripts` directory; paths supplied to the script can be anywhere below that root. File names are direct children of the selected folder. Scans are not recursive.

## Setup for each workspace

Create a dedicated bucket or choose an existing bucket with a distinct prefix. Add non-secret settings inside the existing YAML block of the workspace root `ENV.md` (merge `media` into `resources` if that mapping exists):

```yaml
resources:
  media:
    endpoint: https://ACCOUNT_ID.r2.cloudflarestorage.com
    bucket: your-workspace-bucket
    prefix: ""
```

The script reads `ENV.md` from the workspace root through the target folder. An optional child `ENV.md` can override individual `resources.media` values; absent values are inherited. All values must be quoted strings when YAML would otherwise treat them as another type. Keep only non-secret settings here: the workspace may be synced or backed up regardless of Git ignores. The script does not read `.env` for media configuration.

On the first transfer on each computer, the script looks for the standard `cloudflare-r2` credential in the machine-local Knowledge Protocol credentials file. If neither that credential nor the runtime variables below are available, it asks permission in an interactive terminal before requesting the R2 access key ID and secret key with hidden input. It tests read access before saving; never paste credentials into a chat. On non-interactive hosts it stops and explains that a local terminal is required. The same name can hold different keys on different people's computers, with each key scoped by Cloudflare to the buckets that person may access.

For managed runtimes, use the standard secret variables `CLOUDFLARE_R2_ACCESS_KEY_ID` and `CLOUDFLARE_R2_SECRET_ACCESS_KEY`. If there is no local `cloudflare-r2` credential, the script checks that pair in the process environment. Both variables must be set together; a partial pair fails with an error. The local credential has priority when both sources exist. Configure secret values through the runtime's own secret manager, outside `ENV.md`; recreating the runtime may be required. `OPENAI_API_KEY` can similarly be passed through when `credential_run.py` is explicitly invoked with that variable and no matching local token exists.

When guiding a user, give a complete copyable command with the correct workspace path, platform shell, operation and filename. Explain that the terminal first asks for consent and then prompts for the keys; the input is hidden. Do not embed a real key or a key placeholder in shell command arguments, since commands may be recorded in shell history. If the requested operation is an upload, make clear that it proceeds after successful setup.

- macOS and Linux: `~/.knowledge-protocol/credentials`
- Windows: `%USERPROFILE%\.knowledge-protocol\credentials`

The file is local and must not be placed in a synced or shared directory. On macOS and Linux the script sets directory permissions to `700` and file permissions to `600`; on Windows it relies on the user's existing access controls on the user profile (verify those controls). The file is plain text, not an encrypted vault. OS account compromise or local backups may expose it. Legacy media keys `credential`, `profile`, `access_key_env`, and `secret_key_env` in `ENV.md` are accepted but ignored; use the standard local name and variables above. Credentials are never stored in `ENV.md`.

The same local file may hold named OpenAI or other single-token credentials for use by multiple workspaces. For example, `ENV.md` can declare `credentials: {openai: openai-default}` and the user can run `python3 scripts/credentials_setup.py openai-default --type openai` to enter the key privately. Use `--type token` for another service. This saves the token without testing it. To start a program with a named token in its process environment, run `python3 scripts/credential_run.py openai-default OPENAI_API_KEY -- program args`. The calling agent or user selects the name from the inherited ENV.md; the wrapper does not parse ENV.md itself. Existing applications do not automatically read this file; each integration must explicitly use the wrapper or shared credential helper. Multi-field services need a dedicated integration.

## Explicit operations

From the workspace root, using the Python interpreter with boto3 installed:

```sh
python3 scripts/media_transfer.py scan 'workspace/path/to/folder'
python3 scripts/media_transfer.py upload 'workspace/path/to/folder' 'video.mp4' 'image.png'
python3 scripts/media_transfer.py download 'workspace/path/to/folder' 'video.mp4'
python3 scripts/media_transfer.py link 'workspace/path/to/folder' 'video.mp4'
```

Link reads the named item from `MEDIA.md`, checks the configured bucket and object size, and generates a private R2 URL valid for seven days, without requiring the local media file or AI Studio. The URL grants access to its holder; do not save it in `MEDIA.md`. Some ChatGPT clients append tracking parameters that invalidate direct R2 signatures: when sharing through ChatGPT, prefer Storage MCP `get_media_link`, which provides a protected redirect.

Scan creates or updates a `MEDIA.md` for direct media files. It never contacts R2. Upload acts only on the named files, writes each version to a new object key, downloads that object through a streaming hash check, and records the verified reference. Download requires an existing verified reference and creates a file only after checking its full size and SHA-256; it refuses to overwrite an existing file. An object uploaded before a failed verification or concurrent manifest edit may remain unreferenced and must be reviewed separately. Large files use multipart upload, but interrupted uploads are not guaranteed to resume across runs. Verification reads every uploaded byte back and therefore takes additional time and bandwidth.

A `MEDIA.md` is a shared map, not a backup. Do not remove originals based solely on the manifest. Git ignore settings do not block Syncthing; configure video exclusions separately and test them before cleaning up copies. This experiment does not sync folders automatically, enforce image limits, delete objects, or register assets in AI Studio. R2 access, bucket retention, permissions and restore must be verified for each workspace and deployment.

## Storage MCP

An authenticated Storage MCP client can use its media-upload widget where available. It reads the destination from inherited `ENV.md` and the two R2 credentials from that client's own environment in Storage MCP; it does not read the Mac or runtime credential store. The browser uploads to R2 and the server verifies the object before recording it in the same `MEDIA.md` format. The widget currently limits individual files to 500 MiB and depends on compatible host UI, CSP and bucket CORS. Generate temporary read links on request; do not store them in the manifest.
