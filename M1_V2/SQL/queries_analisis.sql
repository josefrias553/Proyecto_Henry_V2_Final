with top_5_productos as (
    select s1.ProductID, SUM(s1.Quantity) as total
    from sales s1
    group by s1.ProductID
    order by total desc
    limit 5
),
ventas_por_vendedor as (
    select s2.ProductID, s2.SalesPersonID, SUM(s2.Quantity) as total_vendedor
    from sales s2
    where s2.ProductID in (select productid from top_5_productos)
    group by s2.ProductID, s2.SalesPersonID
),
vendedor_top_por_producto as (
    select spv.productid, spv.salespersonid, spv.total_vendedor
    from ventas_por_vendedor spv
    where spv.total_vendedor = (
        select MAX(spv1.total_vendedor)
        from ventas_por_vendedor spv1
        where spv1.productid = spv.productid)
),
porcentaje_vendedor as (
    select
    	vtpp.productid,
    	vtpp.salespersonid,
    	vtpp.total_vendedor,
    	t5p.total as total_producto,
    	ROUND((vtpp.total_vendedor / t5p.total) * 100, 2) as porcentaje_participacion
    from vendedor_top_por_producto vtpp
    join top_5_productos t5p on vtpp.productid = t5p.productid
)
select *
from porcentaje_vendedor pv
where (pv.total_vendedor / pv.total_producto) * 100 > 10
order by porcentaje_participacion desc;

-- -- -- -- -- --

with top_5_productos as (
    select s1.ProductID, COUNT(distinct s1.CustomerID) as clientes_unicos, SUM(s1.Quantity) as total
    from sales s1
    group by s1.ProductID
    order by total desc
    limit 5
),
totales as (
    select COUNT(distinct CustomerID) as clientes_totales
    from sales
)
select t5p.productid, t5p.clientes_unicos, t.clientes_totales, ROUND((t5p.clientes_unicos * 100.0 / t.clientes_totales), 2) as porcentaje
from top_5_productos t5p
cross join totales t

-- -- -- -- -- --

with top_5_productos as (
    select s1.ProductID, SUM(s1.Quantity) as total
    from sales s1
    group by s1.ProductID
    order by total desc
    limit 5
),
categoria_del_top as (
	select p.CategoryID
	from products p
	join top_5_productos t5p on p.ProductID = t5p.productid
	group by categoryid
),
productos_por_categoria as (
	select p.ProductID, p.CategoryID
	from products p
	join categoria_del_top cdp on cdp.categoryid = p.CategoryID
),
total_de_unidades_en_categorias as (
	select ppc.categoryid, SUM(s.Quantity) over (partition by ppc.categoryid) as total
	from sales s
	join productos_por_categoria ppc on ppc.productid = s.ProductID
)
select p.CategoryID, t5p.ProductID, t5p.total, tuc.total, (t5p.total / tuc.total) * 100 as proporcion
from top_5_productos t5p
join products p on t5p.ProductID = p.ProductID
join total_de_unidades_en_categorias tuc on p.CategoryID = tuc.categoryid
group by p.CategoryID, t5p.ProductID, t5p.total, tuc.total

-- -- -- -- -- --

with top_10_productos as (
	select s.ProductID, SUM(s.Quantity) as total
	from sales s
	group by s.ProductID
	order by total desc
	limit 10
),
categoria_del_top as (
	select t10p.productid, p.CategoryID
	from top_10_productos t10p
	join products p on t10p.productid = p.ProductID
),
productos_segun_categoria as (
	select p.ProductID, p.CategoryID
	from categoria_del_top cdt
	join products p on cdt.categoryid  = p.CategoryID
	group by p.ProductID, p.CategoryID
),
total_por_categoria as (
	select psc.productid, psc.categoryid, SUM(s.Quantity) as total
	from productos_segun_categoria psc
	join sales s on psc.productid = s.ProductID
	group by psc.productid, psc.categoryid
),
ranking_productos as (
	select tpc.productid, tpc.categoryid, tpc.total, rank() over (partition by tpc.categoryid order by tpc.total desc) as ranking
	from total_por_categoria tpc
)
select rp.productid, rp.categoryid, rp.ranking
from ranking_productos as rp
join top_10_productos t10p on rp.productid = t10p.productid
