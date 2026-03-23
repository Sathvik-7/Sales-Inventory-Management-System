CREATE PROCEDURE UpdateInventory
    @ProductID INT,
    @ChangeQty INT,
    @Reason NVARCHAR(100)
AS
BEGIN
    UPDATE Products
    SET StockQuantity = StockQuantity + @ChangeQty
    WHERE ProductID = @ProductID;

    INSERT INTO InventoryLog (ProductID, Date, ChangeQuantity, Reason)
    VALUES (@ProductID, GETDATE(), @ChangeQty, @Reason);
END