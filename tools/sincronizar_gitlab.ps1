# Sincroniza a cópia institucional no GitLab da ANA com o repositório de publicação no GitHub.
#
# GitHub (publicação, acesso externo):  https://github.com/7it0/soe-salas-3R471L
# GitLab da ANA (cópia institucional):  https://gitlab.agencia.gov.br/soe/soe-salas-3R471L  (só na rede da ANA ou com VPN)
#
# Uso: clique duas vezes em sincronizar_gitlab.bat (mesma pasta) com a VPN da ANA ligada.
# Na primeira vez, o Git pede usuário e token do GitLab (token com escopo write_repository),
# e o Gerenciador de Credenciais do Windows guarda os dois. Nada é digitado neste arquivo.
#
# Agendamento opcional (Agendador de Tarefas do Windows): ação "powershell.exe" com argumentos
#   -ExecutionPolicy Bypass -File "C:\caminho\sincronizar_gitlab.ps1" -Silencioso
# Sem VPN, o script só registra no log que o GitLab está fora de alcance e termina sem erro.

param(
    [string]$Pasta = (Join-Path $HOME 'soe-salas-gitlab'),
    [switch]$Silencioso
)

$GitHub = 'https://github.com/7it0/soe-salas-3R471L.git'
$GitLab = 'https://gitlab.agencia.gov.br/soe/soe-salas-3R471L.git'
$HostGitLab = 'gitlab.agencia.gov.br'
$Log = Join-Path $HOME 'soe-salas-sincronizacao.log'

function Registra($msg) {
    $linha = '{0:yyyy-MM-dd HH:mm:ss}  {1}' -f (Get-Date), $msg
    Add-Content -Path $Log -Value $linha -Encoding UTF8
    if (-not $Silencioso) { Write-Host $msg }
}
function Fim($codigo) {
    if (-not $Silencioso) { Write-Host ''; Read-Host 'Pressione Enter para fechar' | Out-Null }
    exit $codigo
}

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Registra 'ERRO: Git não encontrado. Instale o Git para Windows (https://git-scm.com/download/win) e rode de novo.'
    Fim 1
}

try { Resolve-DnsName $HostGitLab -ErrorAction Stop | Out-Null }
catch {
    Registra "GitLab da ANA fora de alcance ($HostGitLab). Conecte a VPN da ANA e rode de novo. Nada foi alterado."
    Fim 0
}

if (-not (Test-Path (Join-Path $Pasta '.git'))) {
    Registra "Primeira execução: clonando o GitHub em $Pasta (pode levar alguns minutos)..."
    git clone --branch main $GitHub $Pasta
    if ($LASTEXITCODE -ne 0) { Registra 'ERRO ao clonar o GitHub.'; Fim 1 }
    git -C $Pasta remote add gitlab $GitLab
}

if (-not (git -C $Pasta remote | Select-String -SimpleMatch 'gitlab')) { git -C $Pasta remote add gitlab $GitLab }

Registra 'Buscando novidades no GitHub...'
git -C $Pasta fetch origin main
if ($LASTEXITCODE -ne 0) { Registra 'ERRO ao buscar o GitHub (verifique a internet).'; Fim 1 }

# Esta pasta é só espelho: alinha com o GitHub sem misturar edições locais.
git -C $Pasta checkout -q main
git -C $Pasta reset -q --hard origin/main
$ultimo = git -C $Pasta log -1 --format='%h %s'

Registra 'Enviando para o GitLab da ANA...'
git -C $Pasta push gitlab main
if ($LASTEXITCODE -ne 0) {
    Registra 'ERRO ao enviar para o GitLab. Causas comuns: token sem write_repository, ramo main protegido, ou commit feito direto no GitLab (ver PUBLICACAO no SKILL).'
    Fim 1
}
Registra "OK: GitLab atualizado até $ultimo"
Fim 0
