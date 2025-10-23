create trigger supero_unidades_vendidas
after insert
on sales
for each row
begin
	declare total int;

	select SUM(Quantity) into total
	from sales
	where ProductID = new.ProductID;

	if total > 200000 then
		insert into sales_monitoreo(ProductID, ProductName, TotalSale, UmbralDate)
		select new.ProductID, ProductName, total, NOW()
		from products
		where ProductID = new.ProductID;
	end if;
end;

-- -- -- -- -- --

create index idx_sales_productid_quantity on sales(ProductID, Quantity);
create index idx_products_categoryid on products(CategoryID);
create index idx_sales_customerid on sales(CustomerID);