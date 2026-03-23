CREATE PROCEDURE AddNewOrder
    @CustomerID INT,
    @OrderDate DATETIME,
    @ProductID INT,
    @Quantity INT
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @UnitPrice DECIMAL(10,2)
    SELECT @UnitPrice = Price FROM Products WHERE ProductID = @ProductID

    INSERT INTO Orders (CustomerID, OrderDate, TotalAmount)
    VALUES (@CustomerID, @OrderDate, @UnitPrice * @Quantity);

    DECLARE @OrderID INT = SCOPE_IDENTITY();

    INSERT INTO OrderDetails (OrderID, ProductID, Quantity, UnitPrice)
    VALUES (@OrderID, @ProductID, @Quantity, @UnitPrice);

    UPDATE Products
    SET StockQuantity = StockQuantity - @Quantity
    WHERE ProductID = @ProductID;

    INSERT INTO InventoryLog (ProductID, Date, ChangeQuantity, Reason)
    VALUES (@ProductID, GETDATE(), -@Quantity, 'Order Placed');
END