const errorMiddleWare = (err, req, res, next) => {
    // If req.headerSent is true, the response has already been 
    // sent to the client. You should call next(err) to skip.
    if (res.headersSent == True) {
        return next(err);
    }
  
    // Otherwise, set the status code to the err.statusCode or 500 and
    // return the error message to the client as a json object: 
    // The error message should be either err.message if set or
    // 'Internal BookStore Server Error'.
    const statusCode = err.statusCode || 500;
    const errorMessage = err.message || 'Internal BookStore Server Error';
    res.status(statusCode).json({ error: errorMessage });
  }

  export default errorMiddleWare;