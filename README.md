# Instagram Auto Poster

A Python photo queue that selects a local JPEG, pairs it with a caption and previews the next post. This fork of **5l1v3r1/InstagramAutoPoster** keeps account details out of the project files and preserves the original photos.

## Try it offline

1. Place a JPEG you own in `photos/`.
2. Copy `config.example.json` to `config.json` and edit the caption locally.
3. Run `python poster.py` with Python 3.11 or newer. The default preview does not contact Instagram.

The preview displays the selected filename and caption length. Run `python -m unittest -v` to test selection and posting with a simulated client.

## Legacy publishing mode

The original integration uses an unofficial Instagram client. Live compatibility is unverified. The dependencies in `requirements.txt` are only needed for that mode. Review the service’s rules before connecting an account.

Publishing requires both the explicit `--publish` option and the `IG_USERNAME` and `IG_PASSWORD` environment variables. It attempts one upload per invocation. Specify the exact JPEG with `--photo filename.jpg`. Use only media you have permission to share.

## Privacy

Keep credentials out of configuration files and shell history. Local photos, configuration and session files are ignored by Git. The script never deletes the input photo.
