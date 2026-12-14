# toes

`toes` is a tool that downloads YouTube videos of tracks of an album as .m4a files (can be modified to download .mp3) through the YouTube Data API search feature.

# Prerequisites:

1. Read and follow the steps of [YouTube's guide to getting started with YouTube Data API](https://developers.google.com/youtube/data/getting-started) to get your 'client secrets' json file.

2. Create a Genius.com api key in [this website (not sussy website)](https://genius.com/api-clients)

3. Modify the `genius_token` variable in line 15, and the `client_secrets_file` variable in line 41.

## Installation

pip
```bash
pip install toes
```

uv
```bash
uv tool install toes
```

## Usage

(no arguments needed, only interactive mode)

```bash
$ toes
```

## License

This project is licensed under the MIT License - see the LICENSE file for details

---

Fully by quandela / quandelaa
