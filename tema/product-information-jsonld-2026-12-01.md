# Dados estruturados do produto (sections/product-information.liquid), 01/12/2026

**Motivo:** e-mails do Search Console de 01/12 ("Listagens do comerciante": faltavam hasMerchantReturnPolicy e shippingDetails).

## ANTES (linha 4, dentro de <script type="application/ld+json">)
{{ closest.product | structured_data }}

## DEPOIS
JSON-LD próprio, com os mesmos campos do Shopify (nome, marca, categoria, descrição, imagem, SKU, url, ofertas), mais dois campos por oferta:
- **hasMerchantReturnPolicy:** 7 dias, ReturnByMail, FreeReturn, BR. É igual à política de reembolso publicada e às Regras padrão de devolução do Shopify, ligadas em 01/12.
- **shippingDetails:** R$ 10, ou 0 se a variante custa R$ 90 ou mais. Destino BR. Frete do mercado Brasil: R$ 0–10 pelo valor do pedido.

**Se o frete ou a política mudarem:** atualizar este bloco no tema.
**Para voltar ao padrão:** trocar a linha 4 de novo por `{{ closest.product | structured_data }}`.
**Avaliações (aggregateRating/review):** ficam a cargo do Judge.me, quando houver avaliações reais.
