USE streaming_source;

INSERT INTO orders VALUES
(1,'2026-01-05 10:00:00',1,'David Taylor','david.t@email.com','New York','USA',1,'Mountain Bike','Bikes',2,1200.00,2400.00,'completed','2026-01-05 10:00:00'),
(2,'2026-01-06 11:00:00',2,'Jane Doe','jane.d@email.com','Los Angeles','USA',2,'Road Bike','Bikes',1,1500.00,1500.00,'completed','2026-01-06 11:00:00'),
(3,'2026-01-07 12:00:00',3,'Robert Johnson','robert.j@email.com','Chicago','USA',3,'Helmet','Accessories',3,50.00,150.00,'completed','2026-01-07 12:00:00'),
(4,'2026-01-08 09:00:00',4,'Emily Davis','emily.d@email.com','Houston','USA',4,'Gloves','Accessories',2,30.00,60.00,'completed','2026-01-08 09:00:00'),
(5,'2026-01-09 14:00:00',5,'Michael Wilson','michael.w@email.com','Phoenix','USA',5,'Cycling Shorts','Clothing',1,80.00,80.00,'completed','2026-01-09 14:00:00');

INSERT INTO watermark_table VALUES
('orders', '2000-01-01 00:00:00');
