@echo off
setlocal


rem Defina a codificação de caracteres para UTF-8
chcp 65001

rem Use o diretório onde o arquivo em lote foi executado
set app_path=%~dp0

echo %app_path%

echo Gerando novo app

python %app_path%setup.py sdist bdist_wheel

echo Novo app gerado

rem Encontre a pasta que termina com egg-info no diretório atual
for /d %%i in (%app_path%*.egg-info) do (
    set egg_info_folder=%%i
)

if not defined egg_info_folder (
    echo Pasta egg-info não encontrada.
    goto :eof
)

set "version="
rem Extrair o nome da versão criada do arquivo PKG-INFO na pasta egg-info
for /f "tokens=2 delims=: " %%j in ('type %egg_info_folder%\PKG-INFO ^| findstr /i "^Version:"') do (
    if not defined version (
        set "version=%%j"
    )
)

if not defined version (
    echo Versão não encontrada.
    goto :eof
)

echo %app_path%
echo %version%
rem Procurar pelo arquivo correspondente na pasta dist
for %%k in (%app_path%dist\*%version%*.tar.gz) do (
    set tar_file=%%k
)


rem Verifique se o arquivo foi encontrado
if not defined tar_file (
    echo Arquivo correspondente não encontrado.
    goto :eof
)


echo Folder: %egg_info_folder%
echo Versão: %version%
echo File: %tar_file%

rem Faça o upload do arquivo encontrado

echo Fazendo upload do arquivo
twine upload -r dtt_base %tar_file%

if %ERRORLEVEL% equ 0 (
    echo Upload do arquivo %tar_file% feito com sucesso.
) else (
    echo Erro ao fazer upload do arquivo %tar_file%.
)
endlocal