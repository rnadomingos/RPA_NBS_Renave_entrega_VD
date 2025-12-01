# RPA_NBS_Renave_entrega_VD

Os certificados estão contidos no diretório: 
```path
app/certs/[cod_loja]_certificado.pem
app/certs/[cod_loja]_chave.pem
```

para converter os certificados em .pem siga os comandos abaixo:
```bash
openssl pkcs12 -in certificado.pfx -out certificado.pem -clcerts -nokeys
openssl pkcs12 -in certificado.pfx -out chave.pem -nocerts -nodes

```

## SQL para listar renaves entregues
```sql
select rvz.*, rvz.rowid from renave_veiculo_zero rvz
 where cod_empresa_estoque in (71,72,73,74,75)
   and chassi in (select rf.chassi_completo from renave_fila rf
                       where rf.status = 2
                       
                         and rf.cod_operacao = 66
                         and rf.cod_operacao_renave = 30
                         and trunc(dta_cad) >= '28/11/2025')
   and rvz.status_processo = 7
```