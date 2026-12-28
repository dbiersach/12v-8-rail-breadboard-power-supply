# PowerShell 7. Fetch only the public, unencrypted TI PSpice releases.
# Keep the downloaded libraries local. Supply -Archives with a folder containing
# the five TI files under their short names, e.g. SLVMBL9.zip, for offline use.
[CmdletBinding()]
param([string]$Archives)
$ErrorActionPreference = 'Stop'
$target = Join-Path $PSScriptRoot 'private'
$null = New-Item -ItemType Directory -Path $target -Force
$expected = [ordered]@{
    SLVMBL9 = '52a568f08f1eed44961238a1ff10b68c2ce1faa1cdf2c24659b17b1f820f0026'
    SLVMD92 = 'c4e80a200a8da0ffc3c5c26791e985eb9fd369eec1c00c742fad557af098e33c'
    SLVMCU1 = '6e12932012f266953754200559a2169a98f6ec99b91ff1dc326a071184346d3f'
    SLVMAE6 = 'bc86d768c6f3ac6f63c1d9e42fdddc7b3166f0a78be79c3a528bd55094a5d432'
    SLVMBJ2 = 'dc4d940b7cdbed14408533fb509b8911c334adc4291bb10f2e14aaf2d0d0062d'
}
function Get-ModelDigest([byte[]]$Data) {
    [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($Data)).ToLowerInvariant()
}
function Save-ModelBytes([string]$Name, [byte[]]$Data) {
    $path = Join-Path $target $Name
    if (Test-Path -LiteralPath $path) {
        if ((Get-FileHash -LiteralPath $path).Hash -ne (Get-ModelDigest $Data)) {
            throw "Unexpected existing $Name. Preserve local edits and check its version."
        }
    } else {
        [IO.File]::WriteAllBytes($path, $Data)
    }
    Write-Output "$Name  $(Get-ModelDigest $Data)"
}
# Latin-1 is a reversible byte mapping. Only ASCII expressions change.
$encoding = [Text.Encoding]::Latin1
foreach ($id in $expected.Keys) {
    if ($Archives) {
        $archive = (Resolve-Path -LiteralPath (Join-Path $Archives "$id.zip")).Path
    } else {
        $archive = Join-Path $target "$id.zip"
        if (!(Test-Path -LiteralPath $archive)) {
            Invoke-WebRequest -Uri "https://www.ti.com/lit/zip/$id" -OutFile $archive
        }
    }
    $zip = [IO.Compression.ZipFile]::OpenRead($archive)
    try {
        $libs = @($zip.Entries | Where-Object { $_.Name -like '*.lib' })
        if ($libs.Count -ne 1) { throw "Unexpected TI package layout in $id" }
        $bytes = [IO.MemoryStream]::new()
        $stream = $libs[0].Open()
        try { $stream.CopyTo($bytes) } finally { $stream.Dispose() }
        $raw = $bytes.ToArray()
        $bytes.Dispose()
    } finally { $zip.Dispose() }
    if ((Get-ModelDigest $raw) -ne $expected[$id]) {
        throw "Different release of $id. Review the source, model pin order and syntax before using it."
    }
    $s = $encoding.GetString($raw).Replace([string][char]13,'')
    # In the TI gate definitions ^ means exclusive OR. LTspice treats it as a power.
    $s = $s -creplace 'V\(A\) > \{VTHRESH\}\s*\^\s*\+ V\(B\) > \{VTHRESH\}', 'abs((V(A) > {VTHRESH})-(V(B) > {VTHRESH}))'
    $s = $s.Replace('V(YTD) > 0.5 ^ V(IN) > .5','abs((V(YTD) > 0.5)-(V(IN) > .5))')
    if ($id -eq 'SLVMD92') {
        # Use the nominal value without the PSpice Monte Carlo keyword.
        $s = $s.Replace('SW_0 R_U8_R3 59m','SW_0 59m').Replace('.model        R_U8_R3 RES R=1 DEV=47%','* nominal resistor')
    }
    Save-ModelBytes "$id.lib" $encoding.GetBytes($s)
    if ($id -eq 'SLVMCU1') {
        # Bound the frequency calculation while LTspice initializes RT and the logic states.
        $s = $s.Replace('-1e-3/I(V_U3_V44)','1e-3/limit(-I(V_U3_V44),1n,100u)')
        $s = $s.Replace('/((V(U3_FSBY8EN_PRE)','/max(1,(V(U3_FSBY8EN_PRE)')
        Save-ModelBytes 'limited.lib' $encoding.GetBytes($s)
    }
}
