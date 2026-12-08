# Minimal static file server for the UI prototype (localhost only).
# Serves the repo root so the page can load the client PDF from projects/*/input/ (git-ignored).
param([int]$Port = 8765)

$root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$listener = New-Object System.Net.HttpListener
$listener.Prefixes.Add("http://localhost:$Port/")
$listener.Start()
Write-Host "Serving $root at http://localhost:$Port/prototype/"

$types = @{ ".html"="text/html; charset=utf-8"; ".js"="text/javascript"; ".mjs"="text/javascript"; ".css"="text/css";
            ".json"="application/json"; ".pdf"="application/pdf"; ".png"="image/png"; ".svg"="image/svg+xml" }

while ($listener.IsListening) {
  $ctx = $listener.GetContext()
  $res = $ctx.Response
  try {
    $rel  = [Uri]::UnescapeDataString($ctx.Request.Url.AbsolutePath).TrimStart('/')
    if ($rel -eq "") { $rel = "prototype/index.html" }
    if ($rel.EndsWith("/")) { $rel += "index.html" }
    $path = [IO.Path]::GetFullPath((Join-Path $root $rel))
    if (-not $path.StartsWith($root) -or -not (Test-Path -LiteralPath $path -PathType Leaf)) {
      $res.StatusCode = 404
    } else {
      $ext = [IO.Path]::GetExtension($path).ToLower()
      $res.ContentType = $(if ($types.ContainsKey($ext)) { $types[$ext] } else { "application/octet-stream" })
      $res.AddHeader("Accept-Ranges", "bytes")
      $fs = [IO.File]::OpenRead($path)
      $len = $fs.Length; $start = 0; $end = $len - 1
      $range = $ctx.Request.Headers["Range"]
      if ($range -match "bytes=(\d*)-(\d*)") {
        if ($matches[1]) { $start = [long]$matches[1] }
        if ($matches[2]) { $end = [Math]::Min([long]$matches[2], $len - 1) }
        $res.StatusCode = 206
        $res.AddHeader("Content-Range", "bytes $start-$end/$len")
      }
      $count = $end - $start + 1
      $res.ContentLength64 = $count
      $fs.Seek($start, 'Begin') | Out-Null
      $buf = New-Object byte[] 65536
      while ($count -gt 0) {
        $n = $fs.Read($buf, 0, [Math]::Min($buf.Length, $count))
        if ($n -le 0) { break }
        $res.OutputStream.Write($buf, 0, $n); $count -= $n
      }
      $fs.Close()
    }
  } catch { } finally { try { $res.Close() } catch { } }
}
