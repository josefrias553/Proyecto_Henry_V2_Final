create table sales_monitoreo (
	id int auto_increment primary key,
    ProductID int not null,
    ProductName varchar(255) not null,
    TotalSale int not null,
    UmbralDate datetime not null
);

-- -- -- -- -- --

insert into sales(SalesPersonID, CustomerID, ProductID, Quantity)
values(9, 84, 103, 1876)