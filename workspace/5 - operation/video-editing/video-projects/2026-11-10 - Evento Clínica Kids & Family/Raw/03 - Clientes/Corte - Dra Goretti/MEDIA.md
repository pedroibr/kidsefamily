# Media inventory

Optional inventory of direct media files. Remote references require independent verification.

<!-- media-inventory:start -->
```json
{
  "version": 1,
  "items": [
    {
      "path": "Camera 1 - Goretti - cliente.mp4",
      "remote": null,
      "bytes": 24487932,
      "sha256": "b2b8e62038877587c91c3248c5ae488aaf234089a2fe76944737a64cdceb69a9",
      "mime_type": "video/mp4"
    },
    {
      "path": "Camera 2 - Goretti - cliente.mp4",
      "remote": null,
      "bytes": 34901226,
      "sha256": "374c6e135e9bff46d57b819d80593637cbfde8c85c5250f7f0930b92726eb490",
      "mime_type": "video/mp4"
    },
    {
      "path": "Corte - Dra Goretti - cliente.mp4",
      "remote": {
        "provider": "r2",
        "bucket": "kids-family-media-20261122",
        "key": "workspace/5 - operation/video-editing/video-projects/2026-11-10 - Evento Clínica Kids & Family/Raw/03 - Clientes/Corte - Dra Goretti/.media-objects/2077ffb0bf82409fb6549f1c6dde9040/Corte - Dra Goretti - cliente.mp4",
        "sha256": "bbe7d7139c674725ed2db91a2e745c0fc8dc735ff9b28cdcc16b1b25331d9545",
        "bytes": 13497936,
        "verified_at": "2026-11-22T14:51:01.935720+00:00"
      },
      "bytes": 13497936,
      "sha256": "bbe7d7139c674725ed2db91a2e745c0fc8dc735ff9b28cdcc16b1b25331d9545",
      "mime_type": "video/mp4"
    }
  ]
}
```
<!-- media-inventory:end -->
