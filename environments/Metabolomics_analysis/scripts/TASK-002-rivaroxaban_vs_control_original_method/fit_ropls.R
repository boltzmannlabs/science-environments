library(methods)
library(ropls)
prefix <- paste0(sub("/$", "", Sys.getenv("METAB_SCRATCH_DIR", "scratch")), "/")
inp <- read.delim(paste0(prefix, 'metab_01b_ropls_input.tsv'), check.names=FALSE)
stopifnot(nrow(inp)==8, identical(as.character(inp$sample),c('NC1','NC2','NC3','NC4','R01','R02','R03','R04')))
x <- as.matrix(inp[, -1, drop=FALSE]); storage.mode(x) <- 'double'
rownames(x) <- inp$sample
y <- factor(c(rep('PBS',4), rep('rivaroxaban',4)), levels=c('PBS','rivaroxaban'))
set.seed(15531)
fit <- opls(x, y, predI=1, orthoI=1, crossvalI=7, permI=200, scaleC='pareto', log10L=FALSE, printL=FALSE, plotL=FALSE)
print(fit@summaryDF)
stopifnot(identical(fit@typeC,'OPLS-DA'), nrow(fit@suppLs[['permMN']])==201)
v <- fit@vipVn
stopifnot(length(v)==ncol(x), !anyNA(v))
write.csv(data.frame(feature=colnames(x), vip=as.numeric(v[colnames(x)])),paste0(prefix,'metab_01b_vip.csv'),row.names=FALSE)
s <- fit@summaryDF
write.csv(data.frame(model_type=fit@typeC,ropls_version=as.character(packageVersion('ropls')), R2Y=s[1,'R2Y(cum)'],Q2=s[1,'Q2(cum)'],pR2Y=s[1,'pR2Y'],pQ2=s[1,'pQ2']),paste0(prefix,'metab_01b_model_stats.csv'),row.names=FALSE)
